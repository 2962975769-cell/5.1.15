from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _


class SkillCategory(models.Model):
    name = models.CharField(_('category name'), max_length=50, unique=True)
    name_zh = models.CharField(_('chinese name'), max_length=50, blank=True)
    description = models.TextField(_('description'), max_length=200, blank=True)
    parent = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='subcategories'
    )
    icon = models.CharField(_('icon'), max_length=50, blank=True)
    sort_order = models.IntegerField(_('sort order'), default=0)
    
    class Meta:
        db_table = 'skill_categories'
        verbose_name = _('skill category')
        verbose_name_plural = _('skill categories')
        ordering = ['sort_order', 'name']
    
    def __str__(self):
        return self.name_zh or self.name


class Skill(models.Model):
    STATUS_CHOICES = [
        ('draft', _('Draft')),
        ('active', _('Active')),
        ('paused', _('Paused')),
        ('completed', _('Completed')),
        ('cancelled', _('Cancelled')),
    ]
    
    TYPE_CHOICES = [
        ('offer', _('Offer Service')),
        ('request', _('Request Help')),
    ]
    
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='skills'
    )
    category = models.ForeignKey(
        SkillCategory,
        on_delete=models.SET_NULL,
        null=True,
        related_name='skills'
    )
    
    title = models.CharField(_('title'), max_length=100)
    description = models.TextField(_('description'), max_length=1000)
    type = models.CharField(_('type'), max_length=20, choices=TYPE_CHOICES, default='offer')
    
    hourly_rate = models.IntegerField(_('hourly rate in time coins'), default=1)
    min_hours = models.IntegerField(_('minimum hours'), default=1)
    max_hours = models.IntegerField(_('maximum hours'), null=True, blank=True)
    
    latitude = models.FloatField(_('latitude'), null=True, blank=True)
    longitude = models.FloatField(_('longitude'), null=True, blank=True)
    location_name = models.CharField(_('location name'), max_length=100, blank=True)
    
    tags = models.CharField(_('tags'), max_length=200, blank=True, help_text='Comma separated')
    
    status = models.CharField(_('status'), max_length=20, choices=STATUS_CHOICES, default='active')
    
    total_bookings = models.IntegerField(_('total bookings'), default=0)
    average_rating = models.FloatField(_('average rating'), default=0.0)
    review_count = models.IntegerField(_('review count'), default=0)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'skills'
        verbose_name = _('skill')
        verbose_name_plural = _('skills')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.owner.username}"
    
    def get_tags_list(self):
        if not self.tags:
            return []
        return [tag.strip() for tag in self.tags.split(',') if tag.strip()]


class SkillImage(models.Model):
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='skills/')
    caption = models.CharField(_('caption'), max_length=100, blank=True)
    sort_order = models.IntegerField(_('sort order'), default=0)
    
    class Meta:
        db_table = 'skill_images'
        ordering = ['sort_order']
    
    def __str__(self):
        return f"Image for {self.skill.title}"


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', _('Pending')),
        ('confirmed', _('Confirmed')),
        ('in_progress', _('In Progress')),
        ('completed', _('Completed')),
        ('cancelled', _('Cancelled')),
        ('disputed', _('Disputed')),
    ]
    
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='bookings')
    requester = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bookings_made'
    )
    provider = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='bookings_received'
    )
    
    hours = models.IntegerField(_('hours'))
    total_coins = models.IntegerField(_('total coins'))
    
    scheduled_time = models.DateTimeField(_('scheduled time'), null=True, blank=True)
    actual_start_time = models.DateTimeField(_('actual start time'), null=True, blank=True)
    actual_end_time = models.DateTimeField(_('actual end time'), null=True, blank=True)
    
    status = models.CharField(_('status'), max_length=20, choices=STATUS_CHOICES, default='pending')
    
    requester_notes = models.TextField(_('requester notes'), max_length=500, blank=True)
    provider_notes = models.TextField(_('provider notes'), max_length=500, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'bookings'
        verbose_name = _('booking')
        verbose_name_plural = _('bookings')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Booking #{self.id} - {self.skill.title}"
    
    def save(self, *args, **kwargs):
        if not self.total_coins:
            self.total_coins = self.hours * self.skill.hourly_rate
        super().save(*args, **kwargs)
