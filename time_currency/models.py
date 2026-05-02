from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class TimeCoinAccount(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='time_coin_account'
    )
    balance = models.IntegerField(_('balance'), default=0)
    total_earned = models.IntegerField(_('total earned'), default=0)
    total_spent = models.IntegerField(_('total spent'), default=0)
    total_transferred_in = models.IntegerField(_('total transferred in'), default=0)
    total_transferred_out = models.IntegerField(_('total transferred out'), default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'time_coin_accounts'
        verbose_name = _('time coin account')
        verbose_name_plural = _('time coin accounts')
    
    def __str__(self):
        return f"{self.user.username} - {self.balance} coins"


class Transaction(models.Model):
    TRANSACTION_TYPES = [
        ('initial', _('Initial Bonus')),
        ('earned', _('Earned from Service')),
        ('spent', _('Spent on Service')),
        ('transfer_in', _('Transfer In')),
        ('transfer_out', _('Transfer Out')),
        ('refund', _('Refund')),
        ('penalty', _('Penalty')),
        ('bonus', _('Bonus')),
    ]
    
    STATUS_CHOICES = [
        ('pending', _('Pending')),
        ('completed', _('Completed')),
        ('cancelled', _('Cancelled')),
        ('failed', _('Failed')),
    ]
    
    account = models.ForeignKey(
        TimeCoinAccount,
        on_delete=models.CASCADE,
        related_name='transactions'
    )
    transaction_type = models.CharField(
        _('transaction type'),
        max_length=20,
        choices=TRANSACTION_TYPES
    )
    amount = models.IntegerField(_('amount'))
    balance_before = models.IntegerField(_('balance before'))
    balance_after = models.IntegerField(_('balance after'))
    
    related_account = models.ForeignKey(
        TimeCoinAccount,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='related_transactions'
    )
    related_booking = models.ForeignKey(
        'skills.Booking',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='transactions'
    )
    
    description = models.TextField(_('description'), max_length=200, blank=True)
    status = models.CharField(
        _('status'),
        max_length=20,
        choices=STATUS_CHOICES,
        default='completed'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'transactions'
        verbose_name = _('transaction')
        verbose_name_plural = _('transactions')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Transaction #{self.id} - {self.transaction_type}: {self.amount}"


class DailyLimit(models.Model):
    account = models.ForeignKey(
        TimeCoinAccount,
        on_delete=models.CASCADE,
        related_name='daily_limits'
    )
    date = models.DateField(_('date'))
    spent = models.IntegerField(_('spent today'), default=0)
    earned = models.IntegerField(_('earned today'), default=0)
    transferred = models.IntegerField(_('transferred today'), default=0)
    
    class Meta:
        db_table = 'daily_limits'
        unique_together = ('account', 'date')
        verbose_name = _('daily limit')
        verbose_name_plural = _('daily limits')
    
    def __str__(self):
        return f"{self.account.user.username} - {self.date}"
