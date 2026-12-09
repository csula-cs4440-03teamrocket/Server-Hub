"""
ASGI config for ServerHub project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter # import asgi configiration 
#used for communicating channels to each other of what code to execute
from channels.auth import AuthMiddlewareStack
import whiteboard.routing

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ServerHub.settings')

application = ProtocolTypeRouter({ #Changed from get_asgi_application() to this to add in the configuration options
    'http':get_asgi_application(),
    'websocket':AuthMiddlewareStack(
        URLRouter(
            whiteboard.routing.websocket_urlpatterns
        )
    )

})

