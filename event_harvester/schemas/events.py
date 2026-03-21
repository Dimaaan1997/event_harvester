from datetime import datetime

from pydantic import BaseModel, Field

from event_harvester.enums import (
    EventType,
    LikeOperationType,
    ListenOperationType,
    PlaylistOperationType,
)
from event_harvester.utils.time_utils import utc_now


class BaseEvent(BaseModel):
    user_id: int | None = Field(default=None, description="id пользователя")
    track_id: int = Field(description="id трека")
    event_time: datetime = Field(default_factory=utc_now)
    event_type: EventType = Field(description="тип события")
    operation_type: str = Field(description="тип операции в событии")


class LikeEvent(BaseEvent):
    operation_type: LikeOperationType = Field(description="тип лайка")


class PlaylistEvent(BaseEvent):
    playlist_id: int = Field(description="id плейлиста")
    operation_type: PlaylistOperationType = Field(
        description="тип операции в плейлисте"
    )


class ListeningEvent(BaseEvent):
    operation_type: ListenOperationType = Field(
        description="тип операции с прослушиванием"
    )
