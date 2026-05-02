from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import TimeCoinAccount, Transaction

User = get_user_model()


class UserMinimalSerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'username', 'full_name', 'avatar']
    
    def get_full_name(self, obj):
        return obj.get_full_name()


class TimeCoinAccountSerializer(serializers.ModelSerializer):
    user = UserMinimalSerializer(read_only=True)
    
    class Meta:
        model = TimeCoinAccount
        fields = [
            'id', 'user', 'balance', 'total_earned', 'total_spent',
            'total_transferred_in', 'total_transferred_out',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'user', 'created_at', 'updated_at']


class TransactionSerializer(serializers.ModelSerializer):
    related_account_user = UserMinimalSerializer(
        source='related_account.user',
        read_only=True
    )
    
    class Meta:
        model = Transaction
        fields = [
            'id', 'transaction_type', 'amount', 'balance_before', 'balance_after',
            'related_account', 'related_account_user', 'related_booking',
            'description', 'status', 'created_at'
        ]
        read_only_fields = [
            'id', 'transaction_type', 'amount', 'balance_before', 'balance_after',
            'related_account', 'related_booking', 'status', 'created_at'
        ]


class TransferSerializer(serializers.Serializer):
    to_user_id = serializers.IntegerField(required=True)
    amount = serializers.IntegerField(required=True, min_value=1)
    description = serializers.CharField(max_length=200, required=False, allow_blank=True)
    
    def validate_amount(self, value):
        from django.conf import settings
        daily_limit = settings.TIME_CURRENCY_CONFIG.get('DAILY_LIMIT', 50)
        if value > daily_limit:
            raise serializers.ValidationError(
                f"Transfer amount cannot exceed daily limit of {daily_limit} coins"
            )
        return value


class TransactionTypeSerializer(serializers.Serializer):
    value = serializers.CharField()
    label = serializers.CharField()
