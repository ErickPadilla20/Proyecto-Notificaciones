from rest_framework import serializers
from .models import NotificacionUsuario


class NotificacionSerializer(serializers.ModelSerializer):

    titulo = serializers.CharField(source="notificacion.titulo")
    mensaje = serializers.CharField(source="notificacion.mensaje")
    fecha_creacion = serializers.DateTimeField(source="notificacion.fecha_creacion")

    class Meta:
        model = NotificacionUsuario
        fields = ["id", "titulo", "mensaje", "fecha_creacion", "leida", "fecha_lectura"]