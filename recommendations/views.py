from django.db import transaction
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import UserBehavior, UserFavorite, RecommendationLog
from .serializers import (
    UserBehaviorSerializer,
    UserFavoriteSerializer,
    UserFavoriteCreateSerializer,
    RecommendationSerializer,
    RecommendationLogSerializer,
    InterestCategorySerializer
)
from .services import cf_service, record_behavior
from skills.models import Skill
import json


class RecommendationViewSet(viewsets.ViewSet):
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def for_me(self, request):
        user_id = request.user.id
        n_recommendations = int(request.query_params.get('limit', 10))
        rec_type = request.query_params.get('type', 'hybrid')
        
        if rec_type == 'user_based':
            recommendations = cf_service.user_based_recommendations(
                user_id, n_recommendations
            )
        elif rec_type == 'item_based':
            recommendations = cf_service.item_based_recommendations(
                user_id, n_recommendations
            )
        else:
            recommendations = cf_service.hybrid_recommendations(
                user_id, n_recommendations
            )
        
        for i, rec in enumerate(recommendations):
            RecommendationLog.objects.create(
                user=request.user,
                skill=rec['skill'],
                recommendation_type=rec.get('type', 'hybrid'),
                score=rec['score'],
                rank=i + 1
            )
        
        serializer = RecommendationSerializer(recommendations, many=True, context={'request': request})
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def popular(self, request):
        n_recommendations = int(request.query_params.get('limit', 10))
        
        popular = cf_service._get_popular_recommendations(n_recommendations)
        
        serializer = RecommendationSerializer(popular, many=True, context={'request': request})
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def similar_skills(self, request):
        skill_id = request.query_params.get('skill_id')
        n_similar = int(request.query_params.get('limit', 10))
        
        if not skill_id:
            return Response(
                {'error': 'skill_id parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            skill = Skill.objects.get(id=skill_id)
        except Skill.DoesNotExist:
            return Response(
                {'error': 'Skill not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        similar_skills = Skill.objects.filter(
            category=skill.category,
            status='active'
        ).exclude(id=skill_id)
        
        if skill.tags:
            tags = [t.strip() for t in skill.tags.split(',') if t.strip()]
            if tags:
                from django.db.models import Q
                tag_queries = Q()
                for tag in tags:
                    tag_queries |= Q(tags__icontains=tag)
                similar_skills = similar_skills.filter(tag_queries)
        
        similar_skills = similar_skills.annotate(
            total_bookings=lambda: 0,
            avg_rating=lambda: 0
        ).order_by('-review_count', '-average_rating')[:n_similar]
        
        result = []
        for s in similar_skills:
            result.append({
                'skill': s,
                'score': s.review_count + (s.average_rating * 2),
                'type': 'similar_skills'
            })
        
        serializer = RecommendationSerializer(result, many=True, context={'request': request})
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def my_interests(self, request):
        user_id = request.user.id
        interests = cf_service.get_user_interest_categories(user_id)
        
        result = []
        for item in interests:
            category = item['category']
            result.append({
                'category_id': category.id,
                'category_name': category.name,
                'category_name_zh': category.name_zh or category.name,
                'score': item['score']
            })
        
        serializer = InterestCategorySerializer(result, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'])
    def record_behavior(self, request):
        behavior_type = request.data.get('behavior_type')
        skill_id = request.data.get('skill_id')
        target_user_id = request.data.get('target_user_id')
        search_query = request.data.get('search_query')
        category_id = request.data.get('category_id')
        
        if not behavior_type:
            return Response(
                {'error': 'behavior_type is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        valid_types = ['view', 'search', 'book', 'review', 'message', 'favorite']
        if behavior_type not in valid_types:
            return Response(
                {'error': f'Invalid behavior_type. Valid types: {valid_types}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            behavior = record_behavior(
                user_id=request.user.id,
                behavior_type=behavior_type,
                skill_id=skill_id,
                target_user_id=target_user_id,
                search_query=search_query,
                category_id=category_id
            )
            
            serializer = UserBehaviorSerializer(behavior, context={'request': request})
            return Response(serializer.data, status=status.HTTP_201_CREATED)
            
        except Exception as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['post'])
    def mark_clicked(self, request):
        skill_id = request.data.get('skill_id')
        recommendation_type = request.data.get('recommendation_type', 'hybrid')
        
        if not skill_id:
            return Response(
                {'error': 'skill_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        latest_log = RecommendationLog.objects.filter(
            user=request.user,
            skill_id=skill_id
        ).order_by('-created_at').first()
        
        if latest_log:
            latest_log.was_clicked = True
            latest_log.save()
        
        try:
            skill = Skill.objects.get(id=skill_id)
            record_behavior(
                user_id=request.user.id,
                behavior_type='view',
                skill_id=skill_id
            )
        except Skill.DoesNotExist:
            pass
        
        return Response({'success': True})


class UserFavoriteViewSet(viewsets.ModelViewSet):
    queryset = UserFavorite.objects.select_related('user', 'skill').all()
    serializer_class = UserFavoriteSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return UserFavorite.objects.filter(
            user=self.request.user
        ).select_related('skill', 'skill__owner')
    
    def get_serializer_class(self):
        if self.action == 'create':
            return UserFavoriteCreateSerializer
        return UserFavoriteSerializer
    
    def perform_create(self, serializer):
        skill = serializer.validated_data['skill']
        favorite, created = UserFavorite.objects.get_or_create(
            user=self.request.user,
            skill=skill
        )
        
        if created:
            record_behavior(
                user_id=self.request.user.id,
                behavior_type='favorite',
                skill_id=skill.id
            )
        
        return favorite
    
    @action(detail=False, methods=['post'])
    def toggle(self, request):
        skill_id = request.data.get('skill_id')
        
        if not skill_id:
            return Response(
                {'error': 'skill_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            skill = Skill.objects.get(id=skill_id)
        except Skill.DoesNotExist:
            return Response(
                {'error': 'Skill not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        favorite, created = UserFavorite.objects.get_or_create(
            user=request.user,
            skill=skill
        )
        
        if not created:
            favorite.delete()
            is_favorite = False
        else:
            record_behavior(
                user_id=request.user.id,
                behavior_type='favorite',
                skill_id=skill.id
            )
            is_favorite = True
        
        return Response({
            'skill_id': skill_id,
            'is_favorite': is_favorite
        })
    
    @action(detail=False, methods=['get'])
    def check(self, request):
        skill_id = request.query_params.get('skill_id')
        
        if not skill_id:
            return Response(
                {'error': 'skill_id query parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        is_favorite = UserFavorite.objects.filter(
            user=request.user,
            skill_id=skill_id
        ).exists()
        
        return Response({
            'skill_id': skill_id,
            'is_favorite': is_favorite
        })
