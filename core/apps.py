from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'
    verbose_name = '核心配置'
    
    def ready(self):
        from . import config_cache
        config_cache.initialize_config_cache()
