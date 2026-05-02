from django.db import transaction
from django.utils import timezone
from django.conf import settings
from rest_framework import viewsets, permissions, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import TimeCoinAccount, Transaction, DailyLimit
from .serializers import (
    TimeCoinAccountSerializer,
    TransactionSerializer,
    TransferSerializer,
    TransactionTypeSerializer
)
from django.contrib.auth import get_user_model

User = get_user_model()


class TimeCoinAccountViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TimeCoinAccount.objects.select_related('user').all()
    serializer_class = TimeCoinAccountSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        return TimeCoinAccount.objects.filter(user=user)
    
    @action(detail=False, methods=['get'])
    def my_account(self, request):
        account, created = TimeCoinAccount.objects.get_or_create(
            user=request.user,
            defaults={'balance': settings.TIME_CURRENCY_CONFIG.get('INITIAL_BALANCE', 10)}
        )
        serializer = self.get_serializer(account)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def balance(self, request):
        account, created = TimeCoinAccount.objects.get_or_create(
            user=request.user,
            defaults={'balance': settings.TIME_CURRENCY_CONFIG.get('INITIAL_BALANCE', 10)}
        )
        return Response({'balance': account.balance})


class TransactionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Transaction.objects.select_related(
        'account', 'account__user', 'related_account', 'related_account__user'
    ).all()
    serializer_class = TransactionSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [filters.OrderingFilter, DjangoFilterBackend]
    ordering_fields = ['created_at', 'amount']
    filterset_fields = ['transaction_type', 'status']
    
    def get_queryset(self):
        user = self.request.user
        account, created = TimeCoinAccount.objects.get_or_create(
            user=user,
            defaults={'balance': settings.TIME_CURRENCY_CONFIG.get('INITIAL_BALANCE', 10)}
        )
        return Transaction.objects.filter(account=account)
    
    @action(detail=False, methods=['get'])
    def types(self, request):
        types = [
            {'value': 'initial', 'label': '初始奖励'},
            {'value': 'earned', 'label': '服务收入'},
            {'value': 'spent', 'label': '服务支出'},
            {'value': 'transfer_in', 'label': '转入'},
            {'value': 'transfer_out', 'label': '转出'},
            {'value': 'refund', 'label': '退款'},
            {'value': 'penalty', 'label': '罚金'},
            {'value': 'bonus', 'label': '奖励'},
        ]
        serializer = TransactionTypeSerializer(types, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'])
    def transfer(self, request):
        serializer = TransferSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        to_user_id = serializer.validated_data['to_user_id']
        amount = serializer.validated_data['amount']
        description = serializer.validated_data.get('description', '')
        
        try:
            to_user = User.objects.get(id=to_user_id)
        except User.DoesNotExist:
            return Response(
                {'error': 'Target user not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        if to_user == request.user:
            return Response(
                {'error': 'Cannot transfer to yourself'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        from_account, _ = TimeCoinAccount.objects.get_or_create(
            user=request.user,
            defaults={'balance': settings.TIME_CURRENCY_CONFIG.get('INITIAL_BALANCE', 10)}
        )
        to_account, _ = TimeCoinAccount.objects.get_or_create(
            user=to_user,
            defaults={'balance': settings.TIME_CURRENCY_CONFIG.get('INITIAL_BALANCE', 10)}
        )
        
        if from_account.balance < amount:
            return Response(
                {'error': 'Insufficient balance'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        today = timezone.now().date()
        daily_limit = settings.TIME_CURRENCY_CONFIG.get('DAILY_LIMIT', 50)
        from_daily_limit, _ = DailyLimit.objects.get_or_create(
            account=from_account,
            date=today
        )
        if from_daily_limit.transferred + amount > daily_limit:
            return Response(
                {'error': f'Daily transfer limit exceeded. Remaining: {daily_limit - from_daily_limit.transferred}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            with transaction.atomic():
                balance_before = from_account.balance
                from_account.balance -= amount
                from_account.total_transferred_out += amount
                from_account.save()
                
                to_balance_before = to_account.balance
                to_account.balance += amount
                to_account.total_transferred_in += amount
                to_account.save()
                
                Transaction.objects.create(
                    account=from_account,
                    transaction_type='transfer_out',
                    amount=-amount,
                    balance_before=balance_before,
                    balance_after=from_account.balance,
                    related_account=to_account,
                    description=description or f'Transfer to {to_user.username}',
                    status='completed'
                )
                
                Transaction.objects.create(
                    account=to_account,
                    transaction_type='transfer_in',
                    amount=amount,
                    balance_before=to_balance_before,
                    balance_after=to_account.balance,
                    related_account=from_account,
                    description=description or f'Received from {request.user.username}',
                    status='completed'
                )
                
                from_daily_limit.transferred += amount
                from_daily_limit.save()
                
            return Response({
                'success': True,
                'from_balance': from_account.balance,
                'to_balance': to_account.balance
            })
            
        except Exception as e:
            return Response(
                {'error': f'Transfer failed: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    
    @action(detail=False, methods=['get'])
    def stats(self, request):
        account, _ = TimeCoinAccount.objects.get_or_create(
            user=request.user,
            defaults={'balance': settings.TIME_CURRENCY_CONFIG.get('INITIAL_BALANCE', 10)}
        )
        
        today = timezone.now().date()
        daily_limit, _ = DailyLimit.objects.get_or_create(account=account, date=today)
        
        return Response({
            'balance': account.balance,
            'total_earned': account.total_earned,
            'total_spent': account.total_spent,
            'total_transferred_in': account.total_transferred_in,
            'total_transferred_out': account.total_transferred_out,
            'today': {
                'spent': daily_limit.spent,
                'earned': daily_limit.earned,
                'transferred': daily_limit.transferred
            },
            'daily_limit': settings.TIME_CURRENCY_CONFIG.get('DAILY_LIMIT', 50)
        })
