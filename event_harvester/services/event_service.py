from dataclasses import dataclass

from event_harvester.schemas.events import LikeEvent, ListeningEvent, PlaylistEvent
from event_harvester.settings import settings
from event_harvester.utils.kafka_producer import KafkaProducer


@dataclass
class EventService:

    kafka_producer: KafkaProducer

    async def publish_like_event(self, event: LikeEvent):
        await self.kafka_producer.send(
            topic=settings.broker.like_topic,
            key=str(event.user_id),
            value=event.model_dump(),
        )

    async def publish_playlist_event(self, event: PlaylistEvent):
        await self.kafka_producer.send(
            topic=settings.broker.playlist_topic,
            key=str(event.user_id),
            value=event.model_dump(),
        )

    async def publish_listen_event(self, event: ListeningEvent):
        await self.kafka_producer.send(
            topic=settings.broker.listen_topic,
            key=str(event.user_id),
            value=event.model_dump(),
        )
