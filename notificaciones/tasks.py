from celery import shared_task
from django.contrib.auth.models import User
from .models import Notificacion, NotificacionUsuario


@shared_task
def crear_notificacion_para_usuarios(titulo, mensaje, usuarios_ids):
    """
    Crea una notificación y la asigna a varios usuarios.
    """

    notificacion = Notificacion.objects.create(
        titulo=titulo,
        mensaje=mensaje
    )

    usuarios = User.objects.filter(id__in=usuarios_ids)

    registros = [
        NotificacionUsuario(notificacion=notificacion, usuario=u)
        for u in usuarios
    ]

    NotificacionUsuario.objects.bulk_create(registros)

    """
Redis aquí funciona como broker de mensajes.
Celery envía las tareas a Redis y los workers
las toman desde ahí para ejecutarlas en segundo plano.
Esto evita que el servidor principal se bloquee
cuando hay muchas notificaciones.
"""