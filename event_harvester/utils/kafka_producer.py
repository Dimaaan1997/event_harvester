from decimal import Decimal
from uuid import UUID

import mmh3
import orjson
from aiokafka import AIOKafkaProducer

TYPE_ERROR = "Type not serializable"


class KafkaProducer:

    @staticmethod
    def _key_serializer(key: str | None) -> bytes:
        return key.encode("utf-8") if key else None

    @staticmethod
    def _type_serializer(obj):
        if isinstance(obj, Decimal):
            return float(obj)
        if isinstance(obj, UUID):
            return str(obj)
        raise TypeError(TYPE_ERROR)

    def _value_serializer(self, value: dict) -> bytes:
        return orjson.dumps(value, default=self._key_serializer)

    def __init__(self, kafka_url: str):
        self.producer = AIOKafkaProducer(
            bootstrap_servers=kafka_url,
            value_serializer=self._value_serializer,
            key_serializer=self._key_serializer,
        )

    async def start(self):
        await self.producer.start()

    async def stop(self):
        await self.producer.stop()

    @staticmethod
    def calculate_partition(key: str, partition_number: int) -> int:
        return mmh3.hash(key) % partition_number

    async def send(
        self,
        topic: str,
        value: dict,
        key: str | None = None,
        partition: int | None = None,
        wait: bool = False,
    ):
        if wait:
            return await self.producer.send_and_wait(
                topic=topic, value=value, key=key, partition=partition
            )
        await self.producer.send(topic=topic, value=value, key=key, partition=partition)
