from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TimeCoinAccountViewSet, TransactionViewSet

router = DefaultRouter()
router.register(r'accounts', TimeCoinAccountViewSet, basename='time-coin-account')
router.register(r'transactions', TransactionViewSet, basename='transaction')

urlpatterns = [
    path('', include(router.urls)),
]
