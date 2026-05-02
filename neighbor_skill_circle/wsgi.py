import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'neighbor_skill_circle.settings')

application = get_wsgi_application()
