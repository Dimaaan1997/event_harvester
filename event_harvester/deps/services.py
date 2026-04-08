from typing import Annotated

from fastapi import Depends

from event_harvester.deps.kafka_producer import KafkaProducerDep
from event_harvester.services.event_service import EventService


def get_event_service(kafka_producer: KafkaProducerDep):
    return EventService(kafka_producer=kafka_producer)


EventServiceDep = Annotated[EventService, Depends(get_event_service)]
