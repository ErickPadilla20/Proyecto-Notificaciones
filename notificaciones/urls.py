from django.urls import path
from .views import ListaNotificacionesView, MarcarNotificacionLeidaView

urlpatterns = [
    path("notificaciones/", ListaNotificacionesView.as_view()),
    path("notificaciones/<int:id>/read/", MarcarNotificacionLeidaView.as_view()),
]