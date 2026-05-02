from django.contrib import admin
from django import forms
import json
from .models import ConfigCategory, AppConfig, RecommendationConfig, SystemFeatureFlag


class ConfigCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'name_zh', 'description', 'sort_order')
    list_editable = ('sort_order',)
    search_fields = ('name', 'name_zh', 'description')
    ordering = ['sort_order', 'name']


class AppConfigForm(forms.ModelForm):
    class Meta:
        model = AppConfig
        fields = '__all__'
    
    def clean(self):
        cleaned_data = super().clean()
        value_type = cleaned_data.get('value_type')
        raw_value = cleaned_data.get('raw_value')
        
        if raw_value:
            try:
                if value_type == 'integer':
                    int(raw_value)
                elif value_type == 'float':
                    float(raw_value)
                elif value_type == 'json':
                    json.loads(raw_value)
                elif value_type == 'list':
                    parsed = json.loads(raw_value)
                    if not isinstance(parsed, list):
                        raise forms.ValidationError('列表类型必须是有效的JSON数组')
            except ValueError:
                raise forms.ValidationError(f'值格式与类型 {value_type} 不匹配')
            except json.JSONDecodeError:
                raise forms.ValidationError('无效的JSON格式')
        
        return cleaned_data


class AppConfigAdmin(admin.ModelAdmin):
    form = AppConfigForm
    
    list_display = (
        'key', 'category', 'name', 'value_type', 
        'raw_value', 'default_value', 'is_active', 'is_readonly', 'updated_at'
    )
    list_filter = ('category', 'value_type', 'is_active', 'is_readonly')
    search_fields = ('key', 'name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    list_editable = ('is_active',)
    ordering = ['category', 'key']
    
    fieldsets = (
        (None, {'fields': ('key', 'category', 'name', 'description')}),
        ('值配置', {'fields': ('value_type', 'raw_value', 'default_value')}),
        ('状态', {'fields': ('is_active', 'is_readonly')}),
        ('验证', {'fields': ('validators',)}),
        ('时间戳', {'fields': ('created_at', 'updated_at')}),
    )
    
    def get_readonly_fields(self, request, obj=None):
        readonly = super().get_readonly_fields(request, obj)
        if obj and obj.is_readonly:
            return list(readonly) + ['key', 'category', 'value_type', 'raw_value', 'default_value']
        return readonly


class RecommendationConfigAdmin(admin.ModelAdmin):
    list_display = (
        'key', 'name', 'int_value', 'float_value', 
        'string_value', 'is_active', 'updated_at'
    )
    list_filter = ('is_active',)
    search_fields = ('key', 'name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    list_editable = ('is_active',)
    ordering = ['key']
    
    fieldsets = (
        (None, {'fields': ('key', 'name', 'description')}),
        ('值配置', {'fields': ('int_value', 'float_value', 'string_value', 'json_value')}),
        ('状态', {'fields': ('is_active',)}),
        ('时间戳', {'fields': ('created_at', 'updated_at')}),
    )
    
    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        from .services import recommendation_config_service
        recommendation_config_service.clear_cache()


class SystemFeatureFlagAdmin(admin.ModelAdmin):
    list_display = (
        'key', 'name', 'is_enabled', 'start_date', 
        'end_date', 'is_active_display', 'updated_at'
    )
    list_filter = ('is_enabled',)
    search_fields = ('key', 'name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    list_editable = ('is_enabled',)
    ordering = ['key']
    
    fieldsets = (
        (None, {'fields': ('key', 'name', 'description')}),
        ('启用配置', {'fields': ('is_enabled', 'start_date', 'end_date')}),
        ('时间戳', {'fields': ('created_at', 'updated_at')}),
    )
    
    def is_active_display(self, obj):
        from django.utils.html import format_html
        is_active = obj.is_active()
        color = 'green' if is_active else 'red'
        status = '激活' if is_active else '未激活'
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color, status
        )
    is_active_display.short_description = '当前状态'
    
    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        from .services import feature_flag_service
        feature_flag_service.clear_cache()


admin.site.register(ConfigCategory, ConfigCategoryAdmin)
admin.site.register(AppConfig, AppConfigAdmin)
admin.site.register(RecommendationConfig, RecommendationConfigAdmin)
admin.site.register(SystemFeatureFlag, SystemFeatureFlagAdmin)
