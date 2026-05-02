from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, UserSkillTag


class UserSkillTagInline(admin.TabularInline):
    model = UserSkillTag
    extra = 1


class UserAdmin(BaseUserAdmin):
    inlines = [UserSkillTagInline]
    
    list_display = ('username', 'email', 'first_name', 'last_name', 'credit_score', 'is_verified', 'is_staff')
    list_filter = ('is_staff', 'is_superuser', 'is_verified', 'is_active')
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'email', 'phone', 'avatar', 'bio')}),
        ('Location info', {'fields': ('latitude', 'longitude', 'location_name')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined', 'created_at', 'updated_at')}),
        ('Stats', {'fields': ('credit_score', 'total_reviews', 'is_verified')}),
    )
    readonly_fields = ('created_at', 'updated_at')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    ordering = ('-date_joined',)


admin.site.register(User, UserAdmin)
