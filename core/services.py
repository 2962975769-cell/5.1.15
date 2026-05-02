import json
import threading
from django.conf import settings
from django.utils import timezone
from .models import AppConfig, RecommendationConfig, SystemFeatureFlag, ConfigCategory


class ConfigService:
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._cache = {}
                    cls._instance._cache_time = {}
        return cls._instance
    
    def __init__(self):
        self._cache_ttl = getattr(settings, 'CONFIG_CACHE_TTL', 300)
    
    def _should_refresh(self, key):
        if key not in self._cache_time:
            return True
        elapsed = (timezone.now() - self._cache_time[key]).total_seconds()
        return elapsed > self._cache_ttl
    
    def _update_cache(self, key, value):
        self._cache[key] = value
        self._cache_time[key] = timezone.now()
    
    def get(self, key, default=None, use_cache=True):
        if use_cache and key in self._cache and not self._should_refresh(key):
            return self._cache[key]
        
        try:
            config = AppConfig.objects.select_related('category').get(key=key, is_active=True)
            value = config.get_value(use_default_if_none=True)
            self._update_cache(key, value)
            return value
        except AppConfig.DoesNotExist:
            env_value = self._get_from_env(key)
            if env_value is not None:
                self._update_cache(key, env_value)
                return env_value
            
            self._update_cache(key, default)
            return default
    
    def _get_from_env(self, key):
        import os
        env_key = key.upper().replace('.', '_')
        value = os.getenv(env_key)
        
        if value is None:
            return None
        
        if value.lower() in ('true', 'false', '1', '0', 'yes', 'no', 'y', 'n', 'on', 'off'):
            return value.lower() in ('true', '1', 'yes', 'y', 'on')
        
        try:
            if '.' in value:
                return float(value)
            return int(value)
        except ValueError:
            pass
        
        try:
            if value.startswith('[') or value.startswith('{'):
                return json.loads(value)
        except json.JSONDecodeError:
            pass
        
        return value
    
    def set(self, key, value):
        try:
            config = AppConfig.objects.get(key=key)
            config.value = value
            config.save()
            self._update_cache(key, value)
            return True
        except AppConfig.DoesNotExist:
            return False
    
    def clear_cache(self, key=None):
        if key:
            self._cache.pop(key, None)
            self._cache_time.pop(key, None)
        else:
            self._cache.clear()
            self._cache_time.clear()
    
    def get_all_by_category(self, category_name):
        configs = AppConfig.objects.select_related('category').filter(
            category__name=category_name,
            is_active=True
        )
        return {config.key: config.get_value(use_default_if_none=True) for config in configs}


class RecommendationConfigService:
    _instance = None
    _lock = threading.Lock()
    
    DEFAULT_CONFIGS = {
        'behavior_weight_view': 1.0,
        'behavior_weight_search': 1.5,
        'behavior_weight_message': 2.0,
        'behavior_weight_favorite': 3.0,
        'behavior_weight_book': 4.0,
        'behavior_weight_review': 5.0,
        
        'min_interactions': 2,
        'recommendation_count': 10,
        'similar_user_count': 5,
        'similar_skill_count': 10,
        
        'user_based_weight': 0.5,
        'item_based_weight': 0.5,
        
        'min_similarity_threshold': 0.1,
        'popular_count': 10,
        'rating_weight': 2.0,
    }
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._cache = {}
        return cls._instance
    
    def get(self, key, default=None):
        if key in self._cache:
            return self._cache[key]
        
        try:
            config = RecommendationConfig.objects.get(key=key, is_active=True)
            value = config.value
            self._cache[key] = value
            return value
        except RecommendationConfig.DoesNotExist:
            default_value = self.DEFAULT_CONFIGS.get(key, default)
            self._cache[key] = default_value
            return default_value
    
    def get_behavior_weights(self):
        return {
            'view': self.get('behavior_weight_view', 1.0),
            'search': self.get('behavior_weight_search', 1.5),
            'message': self.get('behavior_weight_message', 2.0),
            'favorite': self.get('behavior_weight_favorite', 3.0),
            'book': self.get('behavior_weight_book', 4.0),
            'review': self.get('behavior_weight_review', 5.0),
        }
    
    def set(self, key, value):
        config, created = RecommendationConfig.objects.get_or_create(
            key=key,
            defaults={'name': key}
        )
        
        if isinstance(value, int):
            config.int_value = value
        elif isinstance(value, float):
            config.float_value = value
        elif isinstance(value, str):
            config.string_value = value
        elif isinstance(value, (dict, list)):
            config.json_value = json.dumps(value, ensure_ascii=False)
        
        config.save()
        self._cache[key] = config.value
        return True
    
    def clear_cache(self):
        self._cache.clear()
    
    def initialize_defaults(self):
        for key, value in self.DEFAULT_CONFIGS.items():
            if not RecommendationConfig.objects.filter(key=key).exists():
                config = RecommendationConfig(key=key, name=key)
                if isinstance(value, int):
                    config.int_value = value
                elif isinstance(value, float):
                    config.float_value = value
                config.save()


class FeatureFlagService:
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._cache = {}
        return cls._instance
    
    def is_enabled(self, key, default=False):
        if key in self._cache:
            return self._cache[key]
        
        try:
            flag = SystemFeatureFlag.objects.get(key=key)
            is_active = flag.is_active()
            self._cache[key] = is_active
            return is_active
        except SystemFeatureFlag.DoesNotExist:
            self._cache[key] = default
            return default
    
    def clear_cache(self):
        self._cache.clear()


config_service = ConfigService()
recommendation_config_service = RecommendationConfigService()
feature_flag_service = FeatureFlagService()
