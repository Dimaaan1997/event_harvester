from contextlib import asynccontextmanager

from fastapi import FastAPI

from event_harvester.logger import log
from event_harvester.settings import settings
from event_harvester.utils.kafka_producer import KafkaProducer


@asynccontextmanager
async def lifespan(app_instance: FastAPI):
    await log.ainfo(event="start", service_name="event-harvester")
    app_instance.state.kafka_producer = KafkaProducer(
        kafka_url=settings.broker.kafka_url
    )
    await app_instance.state.kafka_producer.start()
    await log.ainfo(event="kafka producer started")
    yield
    await app_instance.state.kafka_producer.stop()
    await log.ainfo(event="kafka producer stoped")
    await log.ainfo(event="stop", service_name="event-harvester")
