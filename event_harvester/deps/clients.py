from dataclasses import dataclass
from typing import Annotated

from fastapi.params import Depends

from event_harvester.utils.kafka_producer import KafkaProducer


@dataclass
class ClientDeps:
    kafka_producer: KafkaProducer | None = None


def get_kafka_producer() -> KafkaProducer:
    return ClientDeps.kafka_producer


KafkaProducerDep = Annotated[KafkaProducer, Depends(get_kafka_producer)]
