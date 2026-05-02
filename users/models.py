from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    email = models.EmailField(_('email address'), unique=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio = models.TextField(_('biography'), max_length=500, blank=True)
    phone = models.CharField(_('phone number'), max_length=20, blank=True)
    
    latitude = models.FloatField(_('latitude'), null=True, blank=True)
    longitude = models.FloatField(_('longitude'), null=True, blank=True)
    location_name = models.CharField(_('location name'), max_length=100, blank=True)
    
    credit_score = models.FloatField(_('credit score'), default=5.0)
    total_reviews = models.IntegerField(_('total reviews'), default=0)
    
    is_verified = models.BooleanField(_('verified'), default=False)
    verification_token = models.CharField(max_length=100, blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'users'
        verbose_name = _('user')
        verbose_name_plural = _('users')
    
    def __str__(self):
        return self.username
    
    def get_full_name(self):
        return f"{self.first_name} {self.last_name}".strip() or self.username


class UserSkillTag(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='skill_tags')
    name = models.CharField(_('skill tag name'), max_length=50)
    proficiency = models.IntegerField(_('proficiency level'), default=3, help_text='1-5')
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'user_skill_tags'
        unique_together = ('user', 'name')
        verbose_name = _('user skill tag')
        verbose_name_plural = _('user skill tags')
    
    def __str__(self):
        return f"{self.user.username} - {self.name}"
