# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.stats import Stats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType


class RTCStats(Stats):
    """An RTCStats dictionary represents the stats gathered."""

    def __init__(self, id: str, type: StatsType, timestamp_millis: int) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis)

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RTCStats:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis')
        )

