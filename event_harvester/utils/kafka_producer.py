from aiokafka import AIOKafkaProducer

from event_harvester.utils.json_serializer import JsonSerializer


class KafkaProducer:

    def __init__(self, kafka_url: str):
        self._serializer = JsonSerializer()

        self._producer = AIOKafkaProducer(
            bootstrap_servers=kafka_url,
            value_serializer=self._serializer.value_serializer,
            key_serializer=self._serializer.key_serializer,
        )

    async def start(self):
        await self._producer.start()

    async def stop(self):
        await self._producer.stop()

    async def send(  # pylint: disable=too-many-arguments too-many-positional-arguments
        self,
        topic: str,
        value: dict,
        key: str | None = None,
        partition: int | None = None,
        wait: bool = False,
    ):
        if wait:
            return await self._producer.send_and_wait(
                topic=topic, value=value, key=key, partition=partition
            )
        await self._producer.send(
            topic=topic, value=value, key=key, partition=partition
        )
