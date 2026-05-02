from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import SkillCategoryViewSet, SkillViewSet, BookingViewSet

router = DefaultRouter()
router.register(r'categories', SkillCategoryViewSet, basename='skill-category')
router.register(r'', SkillViewSet, basename='skill')
router.register(r'bookings', BookingViewSet, basename='booking')

urlpatterns = [
    path('', include(router.urls)),
]
