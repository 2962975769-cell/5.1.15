from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class Review(models.Model):
    STATUS_CHOICES = [
        ('active', _('Active')),
        ('hidden', _('Hidden')),
        ('reported', _('Reported')),
    ]
    
    booking = models.ForeignKey(
        'skills.Booking',
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    skill = models.ForeignKey(
        'skills.Skill',
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    
    reviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews_written'
    )
    reviewee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews_received'
    )
    
    rating = models.IntegerField(_('rating'), choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField(_('comment'), max_length=500, blank=True)
    
    communication_rating = models.IntegerField(
        _('communication rating'),
        choices=[(i, str(i)) for i in range(1, 6)],
        null=True,
        blank=True
    )
    punctuality_rating = models.IntegerField(
        _('punctuality rating'),
        choices=[(i, str(i)) for i in range(1, 6)],
        null=True,
        blank=True
    )
    quality_rating = models.IntegerField(
        _('quality rating'),
        choices=[(i, str(i)) for i in range(1, 6)],
        null=True,
        blank=True
    )
    
    is_anonymous = models.BooleanField(_('is anonymous'), default=False)
    status = models.CharField(
        _('status'),
        max_length=20,
        choices=STATUS_CHOICES,
        default='active'
    )
    
    helpful_count = models.IntegerField(_('helpful count'), default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'reviews'
        verbose_name = _('review')
        verbose_name_plural = _('reviews')
        ordering = ['-created_at']
        unique_together = ('booking', 'reviewer')
    
    def __str__(self):
        return f"Review #{self.id} - Rating: {self.rating}/5"
    
    def save(self, *args, **kwargs):
        if not self.rating:
            ratings = [r for r in [self.communication_rating, self.punctuality_rating, self.quality_rating] if r]
            if ratings:
                self.rating = round(sum(ratings) / len(ratings))
        super().save(*args, **kwargs)


class ReviewReply(models.Model):
    review = models.ForeignKey(
        Review,
        on_delete=models.CASCADE,
        related_name='replies'
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='review_replies'
    )
    comment = models.TextField(_('comment'), max_length=300)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'review_replies'
        verbose_name = _('review reply')
        verbose_name_plural = _('review replies')
        ordering = ['created_at']
    
    def __str__(self):
        return f"Reply to Review #{self.review.id} by {self.user.username}"


class ReviewHelpful(models.Model):
    review = models.ForeignKey(
        Review,
        on_delete=models.CASCADE,
        related_name='helpful_votes'
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='helpful_votes'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'review_helpful'
        unique_together = ('review', 'user')
        verbose_name = _('helpful vote')
        verbose_name_plural = _('helpful votes')
    
    def __str__(self):
        return f"{self.user.username} found Review #{self.review.id} helpful"
