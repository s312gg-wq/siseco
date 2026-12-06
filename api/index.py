import os
import sys
from pathlib import Path
from django.core.wsgi import get_wsgi_application

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "siseco.settings")
_django_app = get_wsgi_application()

def app(environ, start_response):
    path = environ.get("PATH_INFO", "/")
    for prefix in ("/api/index.py", "api/index.py", "/api/index", "api/index"):
        if path == prefix or path.startswith(prefix + "/"):
            rest = path[len(prefix):]
            environ["PATH_INFO"] = rest if rest.startswith("/") else ("/" + rest if rest else "/")
            break
    return _django_app(environ, start_response)