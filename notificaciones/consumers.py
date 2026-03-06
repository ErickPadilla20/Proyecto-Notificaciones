import json
from channels.generic.websocket import AsyncWebsocketConsumer


class NotificacionConsumer(AsyncWebsocketConsumer):

    async def connect(self):

        self.usuario = self.scope["user"]

        self.grupo = f"usuario_{self.usuario.id}"

        await self.channel_layer.group_add(
            self.grupo,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):

        await self.channel_layer.group_discard(
            self.grupo,
            self.channel_name
        )

    async def enviar_notificacion(self, event):
        """
        Este método envía la notificación al cliente
        cuando el backend la genera.
        """

        await self.send(
            text_data=json.dumps({
                "titulo": event["titulo"],
                "mensaje": event["mensaje"]
            })
        )