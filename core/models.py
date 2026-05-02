from django.db import models
from django.utils.translation import gettext_lazy as _
import json


class ConfigCategory(models.Model):
    name = models.CharField(_('配置分类名称'), max_length=100, unique=True)
    name_zh = models.CharField(_('中文名称'), max_length=100, blank=True)
    description = models.TextField(_('描述'), max_length=500, blank=True)
    sort_order = models.IntegerField(_('排序'), default=0)
    
    class Meta:
        db_table = 'config_categories'
        verbose_name = _('配置分类')
        verbose_name_plural = _('配置分类')
        ordering = ['sort_order', 'name']
    
    def __str__(self):
        return self.name_zh or self.name


class AppConfig(models.Model):
    VALUE_TYPES = [
        ('string', _('字符串')),
        ('integer', _('整数')),
        ('float', _('浮点数')),
        ('boolean', _('布尔值')),
        ('json', _('JSON对象')),
        ('list', _('列表')),
    ]
    
    key = models.CharField(_('配置键'), max_length=100, unique=True)
    category = models.ForeignKey(
        ConfigCategory,
        on_delete=models.CASCADE,
        related_name='configs',
        verbose_name=_('配置分类')
    )
    
    name = models.CharField(_('配置名称'), max_length=100)
    description = models.TextField(_('配置描述'), max_length=500, blank=True)
    
    value_type = models.CharField(
        _('值类型'),
        max_length=20,
        choices=VALUE_TYPES,
        default='string'
    )
    raw_value = models.TextField(_('原始值'), blank=True, null=True)
    default_value = models.TextField(_('默认值'), blank=True, null=True)
    
    is_active = models.BooleanField(_('是否启用'), default=True)
    is_readonly = models.BooleanField(_('是否只读'), default=False)
    
    validators = models.TextField(_('验证规则'), blank=True, null=True, help_text='JSON格式的验证规则')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'app_configs'
        verbose_name = _('应用配置')
        verbose_name_plural = _('应用配置')
        indexes = [
            models.Index(fields=['key']),
            models.Index(fields=['category', 'is_active']),
        ]
        ordering = ['category', 'key']
    
    def __str__(self):
        return f"{self.category.name} - {self.key}"
    
    @property
    def value(self):
        return self._parse_value(self.raw_value)
    
    @value.setter
    def value(self, val):
        self.raw_value = self._serialize_value(val)
    
    @property
    def default(self):
        return self._parse_value(self.default_value)
    
    def _parse_value(self, raw):
        if raw is None or raw == '':
            return None
        
        if self.value_type == 'string':
            return raw
        elif self.value_type == 'integer':
            try:
                return int(raw)
            except (ValueError, TypeError):
                return 0
        elif self.value_type == 'float':
            try:
                return float(raw)
            except (ValueError, TypeError):
                return 0.0
        elif self.value_type == 'boolean':
            return str(raw).lower() in ('true', '1', 'yes', 'y', 'on')
        elif self.value_type == 'json':
            try:
                return json.loads(raw)
            except (json.JSONDecodeError, TypeError):
                return {}
        elif self.value_type == 'list':
            try:
                return json.loads(raw)
            except (json.JSONDecodeError, TypeError):
                return []
        return raw
    
    def _serialize_value(self, val):
        if val is None:
            return None
        
        if self.value_type == 'string':
            return str(val)
        elif self.value_type in ('integer', 'float', 'boolean'):
            return str(val)
        elif self.value_type in ('json', 'list'):
            return json.dumps(val, ensure_ascii=False)
        return str(val)
    
    def get_value(self, use_default_if_none=True):
        if self.raw_value is not None and self.raw_value != '':
            return self.value
        if use_default_if_none:
            return self.default
        return None


class RecommendationConfig(models.Model):
    key = models.CharField(_('配置键'), max_length=100, unique=True)
    name = models.CharField(_('配置名称'), max_length=100)
    description = models.TextField(_('描述'), max_length=500, blank=True)
    
    float_value = models.FloatField(_('浮点值'), null=True, blank=True)
    int_value = models.IntegerField(_('整数值'), null=True, blank=True)
    string_value = models.CharField(_('字符串值'), max_length=500, blank=True, null=True)
    json_value = models.TextField(_('JSON值'), blank=True, null=True)
    
    is_active = models.BooleanField(_('是否启用'), default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'recommendation_configs'
        verbose_name = _('推荐算法配置')
        verbose_name_plural = _('推荐算法配置')
    
    def __str__(self):
        return f"{self.name} ({self.key})"
    
    @property
    def value(self):
        if self.float_value is not None:
            return self.float_value
        if self.int_value is not None:
            return self.int_value
        if self.string_value is not None:
            return self.string_value
        if self.json_value is not None:
            try:
                return json.loads(self.json_value)
            except (json.JSONDecodeError, TypeError):
                return None
        return None


class SystemFeatureFlag(models.Model):
    key = models.CharField(_('特性标志键'), max_length=100, unique=True)
    name = models.CharField(_('特性名称'), max_length=100)
    description = models.TextField(_('描述'), max_length=500, blank=True)
    
    is_enabled = models.BooleanField(_('是否启用'), default=False)
    
    start_date = models.DateTimeField(_('启用开始时间'), null=True, blank=True)
    end_date = models.DateTimeField(_('启用结束时间'), null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'system_feature_flags'
        verbose_name = _('系统特性标志')
        verbose_name_plural = _('系统特性标志')
    
    def __str__(self):
        return f"{self.name} ({'启用' if self.is_enabled else '禁用'})"
    
    def is_active(self):
        if not self.is_enabled:
            return False
        
        from django.utils import timezone
        now = timezone.now()
        
        if self.start_date and now < self.start_date:
            return False
        
        if self.end_date and now > self.end_date:
            return False
        
        return True
