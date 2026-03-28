# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from kurento_client.core.media_type import MediaType


class MediaLatencyStat:
    """A dictionary that represents the stats gathered."""

    def __init__(self, name: str, type: MediaType, avg: float) -> None:
        self.name: str = name
        self.type: MediaType = type
        self.avg: float = avg

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['name'] = self.name
        result['type'] = self.type
        result['avg'] = self.avg
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> MediaLatencyStat:
        return cls(
            name=data.get('name'),
            type=data.get('type'),
            avg=data.get('avg')
        )

