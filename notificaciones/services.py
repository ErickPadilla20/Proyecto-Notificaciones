from django.utils import timezone
from django.core.exceptions import PermissionDenied
from .models import NotificacionUsuario


def marcar_notificacion_como_leida(usuario_id, notificacion_id):
    """
    Marca una notificación como leída.

    - Si ya estaba leída no pasa nada
    - Guarda la fecha de lectura
    - Verifica que la notificación pertenezca al usuario
    """

    try:
        registro = NotificacionUsuario.objects.get(
            usuario_id=usuario_id,
            notificacion_id=notificacion_id
        )
    except NotificacionUsuario.DoesNotExist:
        raise PermissionDenied("Esta notificación no pertenece al usuario")

    # si ya estaba leída no hacemos nada
    if registro.leida:
        return registro

    registro.leida = True
    registro.fecha_lectura = timezone.now()
    registro.save()

    return registro