import os
from django.core.asgi import get_asgi_application

import utils.transport
import utils.session
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'steamlike_backend.settings')
application = get_asgi_application()
