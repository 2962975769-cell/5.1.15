import os
from pathlib import Path
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()

def get_int_env(key, default=0):
    value = os.getenv(key)
    if value is None:
        return default
    try:
        return int(value)
    except ValueError:
        return default

def get_float_env(key, default=0.0):
    value = os.getenv(key)
    if value is None:
        return default
    try:
        return float(value)
    except ValueError:
        return default

def get_bool_env(key, default=False):
    value = os.getenv(key)
    if value is None:
        return default
    return value.lower() in ('true', '1', 'yes', 'y', 'on')

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.getenv('DJANGO_SECRET_KEY', 'dev-secret-key-2024')

DEBUG = get_bool_env('DJANGO_DEBUG', True)

ALLOWED_HOSTS = os.getenv('DJANGO_ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'rest_framework_simplejwt',
    'corsheaders',
    'channels',
    'django_filters',
    'core',
    'users',
    'skills',
    'time_currency',
    'recommendations',
    'chat',
    'reviews',
    'locations',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'neighbor_skill_circle.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR, 'templates')],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'neighbor_skill_circle.wsgi.application'
ASGI_APPLICATION = 'neighbor_skill_circle.asgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME', 'neighbor_skill_circle'),
        'USER': os.getenv('DB_USER', 'postgres'),
        'PASSWORD': os.getenv('DB_PASSWORD', 'password'),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '5432'),
        'ATOMIC_REQUESTS': get_bool_env('DB_ATOMIC_REQUESTS', False),
        'CONN_MAX_AGE': get_int_env('DB_CONN_MAX_AGE', 60),
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
     'OPTIONS': {'min_length': get_int_env('AUTH_PASSWORD_MIN_LENGTH', 6)}},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = os.getenv('DJANGO_LANGUAGE_CODE', 'zh-hans')
TIME_ZONE = os.getenv('DJANGO_TIME_ZONE', 'Asia/Shanghai')
USE_I18N = True
USE_TZ = True

STATIC_URL = os.getenv('STATIC_URL', '/static/')
STATICFILES_DIRS = [os.path.join(BASE_DIR, 'static')]
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

MEDIA_URL = os.getenv('MEDIA_URL', '/media/')
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

AUTH_USER_MODEL = 'users.User'

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    'DEFAULT_FILTER_BACKENDS': (
        'django_filters.rest_framework.DjangoFilterBackend',
        'rest_framework.filters.SearchFilter',
        'rest_framework.filters.OrderingFilter',
    ),
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': get_int_env('API_PAGE_SIZE', 10),
    'MAX_PAGE_SIZE': get_int_env('API_MAX_PAGE_SIZE', 100),
}

ACCESS_TOKEN_DAYS = get_int_env('JWT_ACCESS_TOKEN_DAYS', 1)
REFRESH_TOKEN_DAYS = get_int_env('JWT_REFRESH_TOKEN_DAYS', 7)

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=ACCESS_TOKEN_DAYS),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=REFRESH_TOKEN_DAYS),
    'ROTATE_REFRESH_TOKENS': get_bool_env('JWT_ROTATE_REFRESH_TOKENS', True),
    'BLACKLIST_AFTER_ROTATION': get_bool_env('JWT_BLACKLIST_AFTER_ROTATION', True),
    'AUTH_HEADER_TYPES': (os.getenv('JWT_AUTH_HEADER_TYPE', 'Bearer'),),
    'SIGNING_KEY': os.getenv('JWT_SIGNING_KEY', SECRET_KEY),
}

CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels_redis.core.RedisChannelLayer',
        'CONFIG': {
            'hosts': [os.getenv('REDIS_URL', 'redis://localhost:6379/0')],
            'capacity': get_int_env('REDIS_CHANNEL_CAPACITY', 100),
            'expiry': get_int_env('REDIS_CHANNEL_EXPIRY', 10),
        },
    },
}

CORS_ALLOW_ALL_ORIGINS = get_bool_env('CORS_ALLOW_ALL_ORIGINS', DEBUG)
if not CORS_ALLOW_ALL_ORIGINS:
    CORS_ALLOWED_ORIGINS = os.getenv(
        'CORS_ALLOWED_ORIGINS',
        'http://localhost:8080,http://127.0.0.1:8080'
    ).split(',')
    CORS_ALLOW_CREDENTIALS = get_bool_env('CORS_ALLOW_CREDENTIALS', True)

CORS_ALLOW_METHODS = os.getenv(
    'CORS_ALLOW_METHODS',
    'GET,POST,PUT,PATCH,DELETE,OPTIONS,HEAD'
).split(',')

CORS_ALLOW_HEADERS = os.getenv(
    'CORS_ALLOW_HEADERS',
    'accept,accept-encoding,authorization,content-type,dnt,origin,user-agent,x-csrftoken,x-requested-with'
).split(',')

TIME_CURRENCY_CONFIG = {
    'INITIAL_BALANCE': get_int_env('TIME_CURRENCY_INITIAL_BALANCE', 10),
    'TRANSFER_FEE': get_int_env('TIME_CURRENCY_TRANSFER_FEE', 0),
    'DAILY_LIMIT': get_int_env('TIME_CURRENCY_DAILY_LIMIT', 50),
    'MIN_TRANSFER_AMOUNT': get_int_env('TIME_CURRENCY_MIN_TRANSFER', 1),
    'MAX_TRANSFER_AMOUNT': get_int_env('TIME_CURRENCY_MAX_TRANSFER', 100),
}

LOCATION_CONFIG = {
    'DEFAULT_RADIUS_KM': get_float_env('LOCATION_DEFAULT_RADIUS_KM', 10.0),
    'MAX_RADIUS_KM': get_float_env('LOCATION_MAX_RADIUS_KM', 100.0),
    'MIN_RADIUS_KM': get_float_env('LOCATION_MIN_RADIUS_KM', 0.1),
    'ENABLE_GEOPY': get_bool_env('LOCATION_ENABLE_GEOPY', True),
}

RECOMMENDATION_CONFIG = {
    'ENABLE_CACHE': get_bool_env('RECOMMENDATION_ENABLE_CACHE', True),
    'CACHE_TTL_SECONDS': get_int_env('RECOMMENDATION_CACHE_TTL', 300),
    'MIN_INTERACTIONS': get_int_env('RECOMMENDATION_MIN_INTERACTIONS', 2),
    'DEFAULT_RECOMMENDATION_COUNT': get_int_env('RECOMMENDATION_DEFAULT_COUNT', 10),
    'MAX_RECOMMENDATION_COUNT': get_int_env('RECOMMENDATION_MAX_COUNT', 50),
    'SIMILAR_USER_COUNT': get_int_env('RECOMMENDATION_SIMILAR_USER_COUNT', 5),
    'SIMILAR_SKILL_COUNT': get_int_env('RECOMMENDATION_SIMILAR_SKILL_COUNT', 10),
    'USER_BASED_WEIGHT': get_float_env('RECOMMENDATION_USER_BASED_WEIGHT', 0.5),
    'ITEM_BASED_WEIGHT': get_float_env('RECOMMENDATION_ITEM_BASED_WEIGHT', 0.5),
    'MIN_SIMILARITY_THRESHOLD': get_float_env('RECOMMENDATION_MIN_SIMILARITY', 0.1),
    'POPULAR_COUNT': get_int_env('RECOMMENDATION_POPULAR_COUNT', 10),
    'BEHAVIOR_WEIGHT_VIEW': get_float_env('BEHAVIOR_WEIGHT_VIEW', 1.0),
    'BEHAVIOR_WEIGHT_SEARCH': get_float_env('BEHAVIOR_WEIGHT_SEARCH', 1.5),
    'BEHAVIOR_WEIGHT_MESSAGE': get_float_env('BEHAVIOR_WEIGHT_MESSAGE', 2.0),
    'BEHAVIOR_WEIGHT_FAVORITE': get_float_env('BEHAVIOR_WEIGHT_FAVORITE', 3.0),
    'BEHAVIOR_WEIGHT_BOOK': get_float_env('BEHAVIOR_WEIGHT_BOOK', 4.0),
    'BEHAVIOR_WEIGHT_REVIEW': get_float_env('BEHAVIOR_WEIGHT_REVIEW', 5.0),
}

CONFIG_CACHE_TTL = get_int_env('CONFIG_CACHE_TTL', 300)

if not DEBUG:
    SECURE_SSL_REDIRECT = get_bool_env('SECURE_SSL_REDIRECT', True)
    SESSION_COOKIE_SECURE = get_bool_env('SESSION_COOKIE_SECURE', True)
    CSRF_COOKIE_SECURE = get_bool_env('CSRF_COOKIE_SECURE', True)
    SECURE_BROWSER_XSS_FILTER = get_bool_env('SECURE_BROWSER_XSS_FILTER', True)
    SECURE_CONTENT_TYPE_NOSNIFF = get_bool_env('SECURE_CONTENT_TYPE_NOSNIFF', True)
    X_FRAME_OPTIONS = os.getenv('X_FRAME_OPTIONS', 'DENY')

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
        'simple': {
            'format': '{levelname} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'formatter': 'verbose' if DEBUG else 'simple',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': os.getenv('LOG_LEVEL', 'INFO'),
    },
    'loggers': {
        'django': {
            'handlers': ['console'],
            'level': os.getenv('DJANGO_LOG_LEVEL', 'INFO'),
            'propagate': False,
        },
        'core': {
            'handlers': ['console'],
            'level': os.getenv('CORE_LOG_LEVEL', 'INFO'),
            'propagate': False,
        },
    },
}
