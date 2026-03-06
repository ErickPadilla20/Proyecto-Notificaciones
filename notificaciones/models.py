from django.db import models
from django.contrib.auth.models import User


class Notificacion(models.Model):
    """
    Modelo principal de la notificación.
    Aquí solo guardamos la información de la notificación,
    no los usuarios directamente porque una notificación
    puede enviarse a muchos usuarios.
    """

    titulo = models.CharField(max_length=255)
    mensaje = models.TextField()

    fecha_creacion = models.DateTimeField(auto_now_add=True)

    # borrado lógico (no se elimina de la BD)
    eliminada = models.BooleanField(default=False)

    def delete(self, *args, **kwargs):
        """
        En lugar de borrar el registro físicamente,
        solo lo marcamos como eliminado.
        """
        self.eliminada = True
        self.save()

    class Meta:
        indexes = [
            models.Index(fields=["fecha_creacion"]),  
            # ayuda cuando queremos ordenar notificaciones por fecha
            models.Index(fields=["eliminada"]),
            # sirve para filtrar rápido las que siguen activas
        ]


class NotificacionUsuario(models.Model):
    """
    Tabla intermedia entre Notificacion y User.

    No usamos ManyToMany directo porque necesitamos
    guardar información adicional como:
    - si el usuario ya la leyó
    - cuándo la leyó
    """

    notificacion = models.ForeignKey(
        Notificacion,
        on_delete=models.CASCADE,
        related_name="usuarios_notificados"
    )

    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="notificaciones"
    )

    leida = models.BooleanField(default=False)
    fecha_lectura = models.DateTimeField(null=True, blank=True)

    class Meta:
        unique_together = ("notificacion", "usuario")
        # evita que se repita la misma notificación para un usuario

        indexes = [
            models.Index(fields=["usuario", "leida"]),
            # útil para buscar notificaciones no leídas de un usuario
            models.Index(fields=["notificacion"]),
        ]