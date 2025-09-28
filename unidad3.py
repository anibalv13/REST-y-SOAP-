"""Punto de entrada de la aplicación.

Inicializa la app Flask (REST) y monta el servicio SOAP bajo la ruta `/soap`
usando `DispatcherMiddleware` para servir ambos desde el mismo proceso.
"""

from app import create_app
from werkzeug.middleware.dispatcher import DispatcherMiddleware
from werkzeug.serving import run_simple
from app.soap import soap_wsgi_app

flask_app = create_app()

# Mount SOAP at /soap and keep Flask app at root
app = DispatcherMiddleware(flask_app, {
    '/soap': soap_wsgi_app
})

if __name__ == "__main__":
    # Serve both REST and SOAP in development using Werkzeug's run_simple.
    run_simple('0.0.0.0', 5000, app, use_debugger=True, use_reloader=True)