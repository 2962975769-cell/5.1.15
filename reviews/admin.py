from django.contrib import admin
from .models import Review, ReviewReply, ReviewHelpful


class ReviewReplyInline(admin.TabularInline):
    model = ReviewReply
    extra = 0
    readonly_fields = ['created_at']


class ReviewHelpfulInline(admin.TabularInline):
    model = ReviewHelpful
    extra = 0
    readonly_fields = ['created_at']


class ReviewAdmin(admin.ModelAdmin):
    inlines = [ReviewReplyInline, ReviewHelpfulInline]
    
    list_display = (
        'id', 'skill', 'reviewer', 'reviewee', 'rating',
        'status', 'helpful_count', 'created_at'
    )
    list_filter = ('rating', 'status')
    search_fields = ('comment', 'reviewer__username', 'reviewee__username')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['-created_at']
    
    fieldsets = (
        (None, {'fields': ('booking', 'skill', 'reviewer', 'reviewee')}),
        ('Ratings', {
            'fields': (
                'rating', 'communication_rating', 'punctuality_rating', 'quality_rating'
            )
        }),
        ('Content', {'fields': ('comment', 'is_anonymous')}),
        ('Status', {'fields': ('status', 'helpful_count')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )


class ReviewReplyAdmin(admin.ModelAdmin):
    list_display = ('id', 'review', 'user', 'created_at')
    search_fields = ('comment', 'user__username')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['-created_at']


class ReviewHelpfulAdmin(admin.ModelAdmin):
    list_display = ('id', 'review', 'user', 'created_at')
    readonly_fields = ('created_at',)


admin.site.register(Review, ReviewAdmin)
admin.site.register(ReviewReply, ReviewReplyAdmin)
admin.site.register(ReviewHelpful, ReviewHelpfulAdmin)
