import json

import aio_pika


class RabbitPublisher:
    def __init__(
        self,
        connection: aio_pika.RobustConnection,
    ):
        self.connection = connection

    async def publish(
        self,
        queue: str,
        message: dict,
    ):
        """Publish a persistent message to a RabbitMQ queue."""

        channel = await self.connection.channel()

        await channel.declare_queue(
            queue,
            durable=True,
        )

        await channel.default_exchange.publish(
            aio_pika.Message(
                body=json.dumps(message).encode(),
                delivery_mode=aio_pika.DeliveryMode.PERSISTENT,
            ),
            routing_key=queue,
        )
