from django.contrib import admin
from .models import TimeCoinAccount, Transaction, DailyLimit


class TransactionInline(admin.TabularInline):
    model = Transaction
    extra = 0
    readonly_fields = ['created_at']
    fields = ['transaction_type', 'amount', 'balance_before', 'balance_after', 'status', 'created_at']


class DailyLimitInline(admin.TabularInline):
    model = DailyLimit
    extra = 0
    fields = ['date', 'spent', 'earned', 'transferred']


class TimeCoinAccountAdmin(admin.ModelAdmin):
    inlines = [TransactionInline, DailyLimitInline]
    
    list_display = (
        'user', 'balance', 'total_earned', 'total_spent',
        'total_transferred_in', 'total_transferred_out', 'updated_at'
    )
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['-updated_at']
    
    fieldsets = (
        (None, {'fields': ('user', 'balance')}),
        ('Stats', {'fields': ('total_earned', 'total_spent', 'total_transferred_in', 'total_transferred_out')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )


class TransactionAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'account', 'transaction_type', 'amount',
        'balance_before', 'balance_after', 'status', 'created_at'
    )
    list_filter = ('transaction_type', 'status')
    search_fields = ('account__user__username', 'description')
    readonly_fields = ('created_at',)
    ordering = ['-created_at']
    
    fieldsets = (
        (None, {'fields': ('account', 'transaction_type', 'amount')}),
        ('Balance', {'fields': ('balance_before', 'balance_after')}),
        ('Related', {'fields': ('related_account', 'related_booking')}),
        ('Details', {'fields': ('description', 'status')}),
        ('Timestamp', {'fields': ('created_at',)}),
    )


admin.site.register(TimeCoinAccount, TimeCoinAccountAdmin)
admin.site.register(Transaction, TransactionAdmin)
