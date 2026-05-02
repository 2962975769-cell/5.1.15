from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AppConfigViewSet,
    RecommendationConfigViewSet,
    SystemFeatureFlagViewSet,
    PublicConfigViewSet
)

router = DefaultRouter()
router.register(r'app', AppConfigViewSet, basename='app-config')
router.register(r'recommendation', RecommendationConfigViewSet, basename='recommendation-config')
router.register(r'feature-flags', SystemFeatureFlagViewSet, basename='feature-flags')
router.register(r'public', PublicConfigViewSet, basename='public-config')

urlpatterns = [
    path('', include(router.urls)),
]
