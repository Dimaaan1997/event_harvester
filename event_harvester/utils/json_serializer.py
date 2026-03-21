from decimal import Decimal
from uuid import UUID

import orjson

TYPE_ERROR = "Type not serializable"


class JsonSerializer:

    @staticmethod
    def key_serializer(key: str | None) -> bytes | None:
        return key.encode("utf-8") if key else None

    @staticmethod
    def default(obj):
        if isinstance(obj, Decimal):
            return float(obj)
        if isinstance(obj, UUID):
            return str(obj)
        raise TypeError(TYPE_ERROR)

    def value_serializer(self, value: dict) -> bytes:
        return orjson.dumps(value, default=self.default)  # pylint: disable=no-member
