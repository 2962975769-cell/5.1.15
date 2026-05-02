from rest_framework import serializers
from .models import AppConfig, RecommendationConfig, SystemFeatureFlag, ConfigCategory


class ConfigCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ConfigCategory
        fields = ['id', 'name', 'name_zh', 'description', 'sort_order']


class AppConfigSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source='category.name', read_only=True)
    value = serializers.SerializerMethodField()
    
    class Meta:
        model = AppConfig
        fields = ['id', 'key', 'name', 'description', 'category', 'category_name',
                  'value_type', 'value', 'is_active', 'is_readonly']
    
    def get_value(self, obj):
        return obj.get_value(use_default_if_none=True)


class RecommendationConfigSerializer(serializers.ModelSerializer):
    value = serializers.SerializerMethodField()
    
    class Meta:
        model = RecommendationConfig
        fields = ['id', 'key', 'name', 'description', 'value', 'is_active']
    
    def get_value(self, obj):
        return obj.value


class SystemFeatureFlagSerializer(serializers.ModelSerializer):
    is_active_now = serializers.SerializerMethodField()
    
    class Meta:
        model = SystemFeatureFlag
        fields = ['id', 'key', 'name', 'description', 'is_enabled', 
                  'is_active_now', 'start_date', 'end_date']
    
    def get_is_active_now(self, obj):
        return obj.is_active()


class PublicConfigSerializer(serializers.Serializer):
    time_currency = serializers.DictField(read_only=True)
    location = serializers.DictField(read_only=True)
    recommendation = serializers.DictField(read_only=True)
    ui = serializers.DictField(read_only=True)
