from datetime import datetime
from time import time
from typing import Any

from fastapi import APIRouter
from fastapi.responses import ORJSONResponse

from event_harvester.deps.services import EventServiceDep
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
    event_service: EventServiceDep,
):
    await event_service.publish_like_event(data)


@router.post("/playlist-event")
async def publish_playlist_event(
    data: PlaylistEvent,
    event_service: EventServiceDep,
):
    await event_service.publish_playlist_event(data)


@router.post("/listen-event")
async def publish_listen_event(
    data: ListeningEvent,
    event_service: EventServiceDep,
):
    await event_service.publish_listen_event(data)
