from django.conf import settings
from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import AppConfig, RecommendationConfig, SystemFeatureFlag, ConfigCategory
from .serializers import (
    AppConfigSerializer,
    RecommendationConfigSerializer,
    SystemFeatureFlagSerializer,
    ConfigCategorySerializer,
    PublicConfigSerializer
)
from .services import config_service, recommendation_config_service, feature_flag_service


class AppConfigViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AppConfig.objects.select_related('category').filter(is_active=True)
    serializer_class = AppConfigSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        qs = super().get_queryset()
        category = self.request.query_params.get('category')
        if category:
            qs = qs.filter(category__name=category)
        return qs


class RecommendationConfigViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RecommendationConfig.objects.filter(is_active=True)
    serializer_class = RecommendationConfigSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def all_configs(self, request):
        from .services import recommendation_config_service
        configs = {}
        for key in recommendation_config_service.DEFAULT_CONFIGS.keys():
            configs[key] = recommendation_config_service.get(
                key, 
                recommendation_config_service.DEFAULT_CONFIGS[key]
            )
        return Response(configs)


class SystemFeatureFlagViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SystemFeatureFlag.objects.all()
    serializer_class = SystemFeatureFlagSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    @action(detail=False, methods=['get'])
    def check(self, request):
        key = request.query_params.get('key')
        if not key:
            return Response(
                {'error': 'key query parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        is_enabled = feature_flag_service.is_enabled(key, default=False)
        return Response({
            'key': key,
            'is_enabled': is_enabled
        })


class PublicConfigViewSet(viewsets.ViewSet):
    permission_classes = [permissions.AllowAny]
    
    @action(detail=False, methods=['get'])
    def public(self, request):
        public_config = {
            'time_currency': {
                'initial_balance': settings.TIME_CURRENCY_CONFIG.get('INITIAL_BALANCE', 10),
                'daily_limit': settings.TIME_CURRENCY_CONFIG.get('DAILY_LIMIT', 50),
                'min_transfer_amount': settings.TIME_CURRENCY_CONFIG.get('MIN_TRANSFER_AMOUNT', 1),
                'max_transfer_amount': settings.TIME_CURRENCY_CONFIG.get('MAX_TRANSFER_AMOUNT', 100),
            },
            'location': {
                'default_radius_km': settings.LOCATION_CONFIG.get('DEFAULT_RADIUS_KM', 10.0),
                'max_radius_km': settings.LOCATION_CONFIG.get('MAX_RADIUS_KM', 100.0),
                'min_radius_km': settings.LOCATION_CONFIG.get('MIN_RADIUS_KM', 0.1),
            },
            'recommendation': {
                'default_count': settings.RECOMMENDATION_CONFIG.get('DEFAULT_RECOMMENDATION_COUNT', 10),
                'max_count': settings.RECOMMENDATION_CONFIG.get('MAX_RECOMMENDATION_COUNT', 50),
                'similar_user_count': settings.RECOMMENDATION_CONFIG.get('SIMILAR_USER_COUNT', 5),
            },
            'ui': {
                'popular_skills_count': config_service.get('ui.popular_skills_count', 6),
                'homepage_feature_count': config_service.get('ui.homepage_feature_count', 6),
                'max_tags_display': config_service.get('ui.max_tags_display', 3),
            }
        }
        return Response(public_config)
    
    @action(detail=False, methods=['get'])
    def initial_balance(self, request):
        return Response({
            'initial_balance': settings.TIME_CURRENCY_CONFIG.get('INITIAL_BALANCE', 10)
        })
    
    @action(detail=False, methods=['get'])
    def default_radius(self, request):
        return Response({
            'default_radius_km': settings.LOCATION_CONFIG.get('DEFAULT_RADIUS_KM', 10.0)
        })
