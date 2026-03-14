from contextlib import asynccontextmanager

from fastapi import FastAPI

from event_harvester.deps.clients import ClientDeps
from event_harvester.logger import log
from event_harvester.settings import settings
from event_harvester.utils.kafka_producer import KafkaProducer


@asynccontextmanager
async def lifespan(app_instance: FastAPI):
    await log.ainfo(event="start", service_name="event-harvester")
    ClientDeps.kafka_producer = KafkaProducer(kafka_url=settings.kafka_url)
    await ClientDeps.kafka_producer.start()
    await log.ainfo(event="kafka producer started")
    yield
    await ClientDeps.kafka_producer.stop()
    await log.ainfo(event="kafka producer stoped")
    await log.ainfo(event="stop", service_name="event-harvester")
