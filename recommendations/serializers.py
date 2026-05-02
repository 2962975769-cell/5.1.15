from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import UserBehavior, UserFavorite, RecommendationLog
from skills.serializers import SkillSerializer

User = get_user_model()


class UserMinimalSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'username', 'full_name', 'avatar', 'credit_score']
    
    def get_full_name(self, obj):
        return obj.get_full_name()


class UserBehaviorSerializer(serializers.ModelSerializer):
    skill = SkillSerializer(read_only=True)
    target_user = UserMinimalSerializer(read_only=True)
    
    class Meta:
        model = UserBehavior
        fields = [
            'id', 'user', 'skill', 'target_user',
            'behavior_type', 'weight', 'search_query', 'category',
            'created_at'
        ]
        read_only_fields = ['id', 'user', 'created_at']


class UserFavoriteSerializer(serializers.ModelSerializer):
    skill = SkillSerializer(read_only=True)
    
    class Meta:
        model = UserFavorite
        fields = ['id', 'user', 'skill', 'created_at']
        read_only_fields = ['id', 'user', 'created_at']


class UserFavoriteCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserFavorite
        fields = ['skill']


class RecommendationSerializer(serializers.Serializer):
    skill = SkillSerializer()
    score = serializers.FloatField()
    type = serializers.CharField()
    sources = serializers.ListField(child=serializers.CharField(), required=False)


class RecommendationLogSerializer(serializers.ModelSerializer):
    skill = SkillSerializer(read_only=True)
    
    class Meta:
        model = RecommendationLog
        fields = [
            'id', 'user', 'skill', 'recommendation_type', 'score', 'rank',
            'was_clicked', 'was_booked', 'created_at'
        ]
        read_only_fields = ['id', 'user', 'created_at']


class InterestCategorySerializer(serializers.Serializer):
    category_id = serializers.IntegerField()
    category_name = serializers.CharField()
    category_name_zh = serializers.CharField()
    score = serializers.FloatField()
