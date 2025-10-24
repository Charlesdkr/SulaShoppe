import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'e_shopping_wireframe.settings')

application = get_wsgi_application()
