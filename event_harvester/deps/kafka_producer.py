from typing import Annotated

from fastapi.params import Depends
from starlette.requests import Request

from event_harvester.utils.kafka_producer import KafkaProducer


def get_kafka_producer(request: Request) -> KafkaProducer:
    return request.app.state.kafka_producer


KafkaProducerDep = Annotated[KafkaProducer, Depends(get_kafka_producer)]
