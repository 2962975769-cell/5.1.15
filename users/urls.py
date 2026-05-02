from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import UserViewSet, UserSkillTagViewSet

router = DefaultRouter()
router.register(r'', UserViewSet, basename='user')
router.register(r'tags', UserSkillTagViewSet, basename='user-skill-tag')

urlpatterns = [
    path('', include(router.urls)),
]
