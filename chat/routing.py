from django.urls import path

from .import consumers

websocket_urlpatterns = [
    path('', consumers.JoinAndLeave.as_asgi())
]