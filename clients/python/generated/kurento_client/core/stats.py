# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType


class Stats:
    """A dictionary that represents the stats gathered."""

    def __init__(self, id: str, type: StatsType, timestamp_millis: int) -> None:
        self.id: str = id
        self.type: StatsType = type
        self.timestamp_millis: int = timestamp_millis

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['id'] = self.id
        result['type'] = self.type
        result['timestampMillis'] = self.timestamp_millis
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Stats:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis')
        )

