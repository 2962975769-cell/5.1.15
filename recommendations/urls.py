from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import RecommendationViewSet, UserFavoriteViewSet

router = DefaultRouter()
router.register(r'', RecommendationViewSet, basename='recommendation')
router.register(r'favorites', UserFavoriteViewSet, basename='user-favorite')

urlpatterns = [
    path('', include(router.urls)),
]
