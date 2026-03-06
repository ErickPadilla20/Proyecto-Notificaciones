from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import NotificacionUsuario
from .serializers import NotificacionSerializer
from .services import marcar_notificacion_como_leida

from django.http import JsonResponse

def index(request):
    return JsonResponse({"message": "notifications working"})
class ListaNotificacionesView(APIView):
    

    permission_classes = [IsAuthenticated]
    def get(self, request):
        """
        Devuelve las notificaciones del usuario autenticado.

        select_related se usa para evitar el problema N+1 queries,
        ya que trae la notificación relacionada en la misma consulta.
        """

        notificaciones = (
            NotificacionUsuario.objects
            .select_related("notificacion")
            .filter(usuario=request.user, notificacion__eliminada=False)
            .order_by("-notificacion__fecha_creacion")
        )

        serializer = NotificacionSerializer(notificaciones, many=True)

        return Response(serializer.data)


class MarcarNotificacionLeidaView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, id):

        marcar_notificacion_como_leida(request.user.id, id)

        return Response({"mensaje": "Notificación marcada como leída"})
    
"""
Si el sistema creciera a millones de usuarios se podrían aplicar varias cosas.
Usar Celery con Redis para procesar el envío de notificaciones en segundo plano y 
separar el sistema de notificaciones como un microservicio independiente al guardar 
notificaciones recientes en Redis para acceso rápido y al usar WebSockets para enviar 
notificaciones en tiempo real dividir (sharding) la tabla NotificacionUsuario si crece 
demasiado.
"""