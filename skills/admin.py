from django.contrib import admin
from .models import SkillCategory, Skill, SkillImage, Booking


class SkillImageInline(admin.TabularInline):
    model = SkillImage
    extra = 1


class SkillAdmin(admin.ModelAdmin):
    inlines = [SkillImageInline]
    
    list_display = ('title', 'owner', 'category', 'type', 'hourly_rate', 'status', 'average_rating', 'created_at')
    list_filter = ('status', 'type', 'category')
    search_fields = ('title', 'description', 'owner__username', 'owner__email')
    readonly_fields = ('total_bookings', 'average_rating', 'review_count', 'created_at', 'updated_at')
    ordering = ['-created_at']
    
    fieldsets = (
        (None, {'fields': ('owner', 'category', 'title', 'description')}),
        ('Details', {'fields': ('type', 'hourly_rate', 'min_hours', 'max_hours')}),
        ('Location', {'fields': ('latitude', 'longitude', 'location_name')}),
        ('Tags', {'fields': ('tags',)}),
        ('Stats', {'fields': ('status', 'total_bookings', 'average_rating', 'review_count')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )


class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'skill', 'requester', 'provider', 'hours', 
        'total_coins', 'status', 'created_at'
    )
    list_filter = ('status',)
    search_fields = ('skill__title', 'requester__username', 'provider__username')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ['-created_at']
    
    fieldsets = (
        (None, {'fields': ('skill', 'requester', 'provider')}),
        ('Details', {'fields': ('hours', 'total_coins', 'status')}),
        ('Schedule', {'fields': ('scheduled_time', 'actual_start_time', 'actual_end_time')}),
        ('Notes', {'fields': ('requester_notes', 'provider_notes')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at')}),
    )


admin.site.register(SkillCategory)
admin.site.register(Skill, SkillAdmin)
admin.site.register(Booking, BookingAdmin)
