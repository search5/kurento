# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.stats import Stats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType
    from kurento_client.core.media_latency_stat import MediaLatencyStat


class ElementStats(Stats):
    """A dictionary that represents the stats gathered in the media element."""

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, input_latency: list[MediaLatencyStat]) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis)
        self.input_latency: list[MediaLatencyStat] = input_latency

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['inputLatency'] = self.input_latency
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ElementStats:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis'),
            input_latency=data.get('inputLatency')
        )

