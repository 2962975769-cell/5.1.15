from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class UserBehavior(models.Model):
    BEHAVIOR_TYPES = [
        ('view', _('View')),
        ('search', _('Search')),
        ('book', _('Book')),
        ('review', _('Review')),
        ('message', _('Message')),
        ('favorite', _('Favorite')),
    ]
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='behaviors'
    )
    skill = models.ForeignKey(
        'skills.Skill',
        on_delete=models.CASCADE,
        related_name='behaviors',
        null=True,
        blank=True
    )
    target_user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='targeted_behaviors',
        null=True,
        blank=True
    )
    
    behavior_type = models.CharField(
        _('behavior type'),
        max_length=20,
        choices=BEHAVIOR_TYPES
    )
    weight = models.FloatField(_('weight'), default=1.0, help_text='Importance of this behavior')
    
    search_query = models.CharField(_('search query'), max_length=200, blank=True)
    category = models.ForeignKey(
        'skills.SkillCategory',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'user_behaviors'
        verbose_name = _('user behavior')
        verbose_name_plural = _('user behaviors')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', '-created_at']),
            models.Index(fields=['skill']),
            models.Index(fields=['behavior_type']),
        ]
    
    def __str__(self):
        return f"{self.user.username} - {self.behavior_type} at {self.created_at}"


class UserFavorite(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='favorites'
    )
    skill = models.ForeignKey(
        'skills.Skill',
        on_delete=models.CASCADE,
        related_name='favorited_by'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'user_favorites'
        unique_together = ('user', 'skill')
        verbose_name = _('user favorite')
        verbose_name_plural = _('user favorites')
    
    def __str__(self):
        return f"{self.user.username} favorited {self.skill.title}"


class RecommendationLog(models.Model):
    RECOMMENDATION_TYPES = [
        ('user_based', _('User-based CF')),
        ('item_based', _('Item-based CF')),
        ('content_based', _('Content-based')),
        ('popular', _('Popular')),
        ('hybrid', _('Hybrid')),
    ]
    
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='recommendations'
    )
    skill = models.ForeignKey(
        'skills.Skill',
        on_delete=models.CASCADE,
        related_name='recommended_to'
    )
    
    recommendation_type = models.CharField(
        _('recommendation type'),
        max_length=20,
        choices=RECOMMENDATION_TYPES
    )
    score = models.FloatField(_('recommendation score'))
    rank = models.IntegerField(_('rank'))
    
    was_clicked = models.BooleanField(_('was clicked'), default=False)
    was_booked = models.BooleanField(_('was booked'), default=False)
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'recommendation_logs'
        verbose_name = _('recommendation log')
        verbose_name_plural = _('recommendation logs')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', '-created_at']),
        ]
    
    def __str__(self):
        return f"Recommendation for {self.user.username}: {self.skill.title} (score: {self.score})"
