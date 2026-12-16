"""Point d'entrée ASGI (pour le déploiement asynchrone)."""
import os
from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "adonai_placement.settings")
application = get_asgi_application()
