import os
import time

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    START_TIME: float = time.time()
    service_name: str = Field(validation_alias="SERVICE_NAME")
    app_debug: bool = Field(validation_alias="SERVICE_APP_DEBUG")

    kafka_url: str = Field(validation_alias="KAFKA_URL")
    like_topic: str = Field(validation_alias="KAFKA_LIKE_TOPIC")
    playlist_topic: str = Field(validation_alias="KAFKA_PLAYLIST_TOPIC")
    listen_topic: str = Field(validation_alias="KAFKA_LISTEN_TOPIC")

    model_config = SettingsConfigDict(
        env_file=os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.env"),
    )


settings = Settings()
