import aio_pika


class RabbitHelper:
    def __init__(
        self,
        url: str,
    ):
        self.url = url
        self.connection: aio_pika.RobustConnection | None = None

    async def get_connection(self) -> aio_pika.RobustConnection:
        """Get or create a robust RabbitMQ connection."""

        if self.connection is None:
            self.connection = await aio_pika.connect_robust(self.url)

        if self.connection is None:
            raise RuntimeError("RabbitMQ connection was not created")

        return self.connection

    async def close(self):
        """Close the RabbitMQ connection if open."""

        if self.connection:
            await self.connection.close()
            self.connection = None
