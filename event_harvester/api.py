from datetime import datetime
from time import time
from typing import Any

from fastapi import APIRouter
from fastapi.responses import ORJSONResponse

from event_harvester.deps.clients import KafkaProducerDep
from event_harvester.schemas.events import LikeEvent, ListeningEvent, PlaylistEvent
from event_harvester.settings import settings

router = APIRouter(responses={404: {"description": "Not found"}})


@router.get("/", response_class=ORJSONResponse)
async def check_health() -> dict[str, Any]:
    health = {
        "timestamp": datetime.now(),
        "type": "event-harvester",
        "uptime": int(time() - settings.START_TIME),
    }
    return health


@router.post("/like-event")
async def publish_like_event(
    data: LikeEvent,
    kafka_client: KafkaProducerDep,
):
    await kafka_client.send(
        topic=settings.like_topic, key=str(data.user_id), value=data.model_dump()
    )


@router.post("/playlist-event")
async def publish_playlist_event(
    data: PlaylistEvent,
    kafka_client: KafkaProducerDep,
):
    await kafka_client.send(
        topic=settings.playlist_topic, key=str(data.user_id), value=data.model_dump()
    )


@router.post("/listen-event")
async def publish_listen_event(
    data: ListeningEvent,
    kafka_client: KafkaProducerDep,
):
    await kafka_client.send(
        topic=settings.listen_topic, key=str(data.user_id), value=data.model_dump()
    )
