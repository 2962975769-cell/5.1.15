def initialize_config_cache():
    try:
        from .services import recommendation_config_service
        recommendation_config_service.initialize_defaults()
    except Exception:
        pass
