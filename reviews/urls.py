from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ReviewViewSet, ReviewReplyViewSet

router = DefaultRouter()
router.register(r'', ReviewViewSet, basename='review')

review_reply_router = DefaultRouter()
review_reply_router.register(r'replies', ReviewReplyViewSet, basename='review-reply')

urlpatterns = [
    path('', include(router.urls)),
    path('<int:review_pk>/', include(review_reply_router.urls)),
]
