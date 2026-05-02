from django.contrib import admin
from .models import UserBehavior, UserFavorite, RecommendationLog


class UserBehaviorAdmin(admin.ModelAdmin):
    list_display = ('user', 'skill', 'target_user', 'behavior_type', 'weight', 'created_at')
    list_filter = ('behavior_type', 'created_at')
    search_fields = ('user__username', 'skill__title', 'search_query')
    readonly_fields = ['created_at']
    ordering = ['-created_at']
    
    fieldsets = (
        (None, {'fields': ('user', 'skill', 'target_user')}),
        ('Behavior', {'fields': ('behavior_type', 'weight')}),
        ('Context', {'fields': ('search_query', 'category')}),
        ('Timestamp', {'fields': ('created_at',)}),
    )


class UserFavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'skill', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'skill__title')
    readonly_fields = ['created_at']
    ordering = ['-created_at']


class RecommendationLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'skill', 'recommendation_type', 'score', 'rank', 
                    'was_clicked', 'was_booked', 'created_at')
    list_filter = ('recommendation_type', 'was_clicked', 'was_booked', 'created_at')
    search_fields = ('user__username', 'skill__title')
    readonly_fields = ['created_at']
    ordering = ['-created_at']


admin.site.register(UserBehavior, UserBehaviorAdmin)
admin.site.register(UserFavorite, UserFavoriteAdmin)
admin.site.register(RecommendationLog, RecommendationLogAdmin)
