import numpy as np
from django.db.models import Q, Count, Avg, F
from django.contrib.auth import get_user_model
from django.conf import settings
from skills.models import Skill, Booking, SkillCategory
from reviews.models import Review
from .models import UserBehavior, UserFavorite
from core.services import recommendation_config_service

User = get_user_model()


class CollaborativeFilteringService:
    def __init__(self):
        self._reload_configs()
    
    def _reload_configs(self):
        self.behavior_weights = recommendation_config_service.get_behavior_weights()
        self.min_interactions = recommendation_config_service.get('min_interactions', 2)
        self.recommendation_count = recommendation_config_service.get('recommendation_count', 10)
        self.similar_user_count = recommendation_config_service.get('similar_user_count', 5)
        self.similar_skill_count = recommendation_config_service.get('similar_skill_count', 10)
        self.user_based_weight = recommendation_config_service.get('user_based_weight', 0.5)
        self.item_based_weight = recommendation_config_service.get('item_based_weight', 0.5)
        self.rating_weight = recommendation_config_service.get('rating_weight', 2.0)
        self.min_similarity_threshold = recommendation_config_service.get('min_similarity_threshold', 0.1)
        self.popular_count = recommendation_config_service.get('popular_count', 10)
    
    def build_user_item_matrix(self, min_interactions=None):
        if min_interactions is None:
            min_interactions = self.min_interactions
        users = list(User.objects.annotate(
            interaction_count=Count('behaviors')
        ).filter(interaction_count__gte=min_interactions))
        
        skills = list(Skill.objects.filter(
            status='active'
        ).annotate(
            interaction_count=Count('behaviors')
        ).filter(interaction_count__gte=1))
        
        if not users or not skills:
            return None, {}, {}
        
        user_to_idx = {user.id: i for i, user in enumerate(users)}
        skill_to_idx = {skill.id: i for i, skill in enumerate(skills)}
        
        n_users = len(users)
        n_skills = len(skills)
        matrix = np.zeros((n_users, n_skills))
        
        behaviors = UserBehavior.objects.select_related('user', 'skill').all()
        
        for behavior in behaviors:
            if behavior.user_id in user_to_idx and behavior.skill_id in skill_to_idx:
                user_idx = user_to_idx[behavior.user_id]
                skill_idx = skill_to_idx[behavior.skill_id]
                weight = self.behavior_weights.get(behavior.behavior_type, 1.0)
                matrix[user_idx, skill_idx] += weight
        
        ratings = Review.objects.select_related('reviewer', 'skill').all()
        for review in ratings:
            if review.reviewer_id in user_to_idx and review.skill_id in skill_to_idx:
                user_idx = user_to_idx[review.reviewer_id]
                skill_idx = skill_to_idx[review.skill_id]
                rating_weight = review.rating * self.rating_weight
                matrix[user_idx, skill_idx] = max(matrix[user_idx, skill_idx], rating_weight)
        
        return matrix, user_to_idx, skill_to_idx
    
    def cosine_similarity(self, matrix):
        if matrix is None or matrix.shape[0] == 0:
            return None
        
        norm = np.linalg.norm(matrix, axis=1, keepdims=True)
        norm[norm == 0] = 1
        normalized = matrix / norm
        similarity = np.dot(normalized, normalized.T)
        
        return similarity
    
    def user_based_recommendations(self, user_id, n_recommendations=None, n_similar_users=None):
        if n_recommendations is None:
            n_recommendations = self.recommendation_count
        if n_similar_users is None:
            n_similar_users = self.similar_user_count
        
        result = self.build_user_item_matrix()
        if result is None:
            return []
        
        matrix, user_to_idx, skill_to_idx = result
        
        if user_id not in user_to_idx:
            return self._get_popular_recommendations(n_recommendations)
        
        user_idx = user_to_idx[user_id]
        user_similarity = self.cosine_similarity(matrix)
        
        if user_similarity is None:
            return self._get_popular_recommendations(n_recommendations)
        
        similar_users = np.argsort(user_similarity[user_idx])[::-1][1:n_similar_users+1]
        
        user_rated = set(np.where(matrix[user_idx] > 0)[0])
        
        recommendation_scores = {}
        
        for sim_user_idx in similar_users:
            sim_score = user_similarity[user_idx, sim_user_idx]
            if sim_score <= 0:
                continue
            
            sim_user_skills = np.where(matrix[sim_user_idx] > 0)[0]
            
            for skill_idx in sim_user_skills:
                if skill_idx not in user_rated:
                    if skill_idx not in recommendation_scores:
                        recommendation_scores[skill_idx] = 0
                    recommendation_scores[skill_idx] += sim_score * matrix[sim_user_idx, skill_idx]
        
        if not recommendation_scores:
            return self._get_popular_recommendations(n_recommendations)
        
        sorted_skills = sorted(recommendation_scores.items(), key=lambda x: x[1], reverse=True)
        
        idx_to_skill = {v: k for k, v in skill_to_idx.items()}
        recommended_skill_ids = [idx_to_skill[idx] for idx, score in sorted_skills[:n_recommendations]]
        
        skills = Skill.objects.filter(
            id__in=recommended_skill_ids,
            status='active'
        ).exclude(owner_id=user_id)
        
        skill_scores = {
            idx_to_skill[idx]: score for idx, score in sorted_skills[:n_recommendations]
        }
        
        result = []
        for skill in skills:
            result.append({
                'skill': skill,
                'score': skill_scores.get(skill.id, 0),
                'type': 'user_based'
            })
        
        return sorted(result, key=lambda x: x['score'], reverse=True)
    
    def item_based_recommendations(self, user_id, n_recommendations=None):
        if n_recommendations is None:
            n_recommendations = self.recommendation_count
        
        result = self.build_user_item_matrix()
        if result is None:
            return []
        
        matrix, user_to_idx, skill_to_idx = result
        
        if user_id not in user_to_idx:
            return self._get_popular_recommendations(n_recommendations)
        
        user_idx = user_to_idx[user_id]
        
        if matrix.shape[1] < 2:
            return self._get_popular_recommendations(n_recommendations)
        
        item_similarity = self.cosine_similarity(matrix.T)
        
        if item_similarity is None:
            return self._get_popular_recommendations(n_recommendations)
        
        user_rated = np.where(matrix[user_idx] > 0)[0]
        
        if len(user_rated) == 0:
            return self._get_popular_recommendations(n_recommendations)
        
        recommendation_scores = {}
        
        for rated_skill_idx in user_rated:
            user_rating = matrix[user_idx, rated_skill_idx]
            
            similar_skills = np.argsort(item_similarity[rated_skill_idx])[::-1][1:self.similar_skill_count+1]
            
            for sim_skill_idx in similar_skills:
                if sim_skill_idx not in user_rated:
                    if sim_skill_idx not in recommendation_scores:
                        recommendation_scores[sim_skill_idx] = 0
                    recommendation_scores[sim_skill_idx] += item_similarity[rated_skill_idx, sim_skill_idx] * user_rating
        
        if not recommendation_scores:
            return self._get_popular_recommendations(n_recommendations)
        
        sorted_skills = sorted(recommendation_scores.items(), key=lambda x: x[1], reverse=True)
        
        idx_to_skill = {v: k for k, v in skill_to_idx.items()}
        
        recommended_skill_ids = [idx_to_skill[idx] for idx, score in sorted_skills[:n_recommendations]]
        
        skills = Skill.objects.filter(
            id__in=recommended_skill_ids,
            status='active'
        ).exclude(owner_id=user_id)
        
        skill_scores = {
            idx_to_skill[idx]: score for idx, score in sorted_skills[:n_recommendations]
        }
        
        result = []
        for skill in skills:
            result.append({
                'skill': skill,
                'score': skill_scores.get(skill.id, 0),
                'type': 'item_based'
            })
        
        return sorted(result, key=lambda x: x['score'], reverse=True)
    
    def hybrid_recommendations(self, user_id, n_recommendations=None):
        if n_recommendations is None:
            n_recommendations = self.recommendation_count
        
        user_based = self.user_based_recommendations(user_id, n_recommendations)
        item_based = self.item_based_recommendations(user_id, n_recommendations)
        
        combined = {}
        
        for rec in user_based:
            skill_id = rec['skill'].id
            if skill_id not in combined:
                combined[skill_id] = {
                    'skill': rec['skill'],
                    'score': 0,
                    'sources': []
                }
            combined[skill_id]['score'] += rec['score'] * self.user_based_weight
            combined[skill_id]['sources'].append('user_based')
        
        for rec in item_based:
            skill_id = rec['skill'].id
            if skill_id not in combined:
                combined[skill_id] = {
                    'skill': rec['skill'],
                    'score': 0,
                    'sources': []
                }
            combined[skill_id]['score'] += rec['score'] * self.item_based_weight
            combined[skill_id]['sources'].append('item_based')
        
        result = [
            {
                'skill': data['skill'],
                'score': data['score'],
                'type': 'hybrid',
                'sources': data['sources']
            }
            for data in combined.values()
        ]
        
        result.sort(key=lambda x: x['score'], reverse=True)
        
        if len(result) < n_recommendations:
            popular = self._get_popular_recommendations(n_recommendations - len(result))
            for rec in popular:
                if rec['skill'].id not in [r['skill'].id for r in result]:
                    result.append(rec)
        
        return result[:n_recommendations]
    
    def _get_popular_recommendations(self, n_recommendations=None):
        if n_recommendations is None:
            n_recommendations = self.popular_count
        
        popular_skills = Skill.objects.filter(
            status='active'
        ).annotate(
            total_bookings=Count('bookings'),
            avg_rating=F('average_rating')
        ).order_by('-total_bookings', '-avg_rating')[:n_recommendations]
        
        result = []
        for skill in popular_skills:
            result.append({
                'skill': skill,
                'score': skill.total_bookings + (skill.avg_rating * self.rating_weight),
                'type': 'popular'
            })
        
        return result
    
    def get_user_interest_categories(self, user_id):
        behaviors = UserBehavior.objects.filter(
            user_id=user_id
        ).select_related('skill', 'category')
        
        category_scores = {}
        
        for behavior in behaviors:
            if behavior.skill and behavior.skill.category:
                category = behavior.skill.category
                weight = self.behavior_weights.get(behavior.behavior_type, 1.0)
                
                if category.id not in category_scores:
                    category_scores[category.id] = {
                        'category': category,
                        'score': 0
                    }
                category_scores[category.id]['score'] += weight
            
            if behavior.category:
                category = behavior.category
                weight = self.behavior_weights.get(behavior.behavior_type, 1.0)
                
                if category.id not in category_scores:
                    category_scores[category.id] = {
                        'category': category,
                        'score': 0
                    }
                category_scores[category.id]['score'] += weight
        
        result = sorted(category_scores.values(), key=lambda x: x['score'], reverse=True)
        return result


def record_behavior(user_id, behavior_type, skill_id=None, target_user_id=None, 
                     search_query=None, category_id=None):
    from .models import UserBehavior
    from skills.models import SkillCategory
    
    behavior = UserBehavior(
        user_id=user_id,
        behavior_type=behavior_type
    )
    
    if skill_id:
        behavior.skill_id = skill_id
    
    if target_user_id:
        behavior.target_user_id = target_user_id
    
    if search_query:
        behavior.search_query = search_query
    
    if category_id:
        behavior.category_id = category_id
    
    behavior.save()
    return behavior


cf_service = CollaborativeFilteringService()
