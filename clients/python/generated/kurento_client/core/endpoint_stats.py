# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.element_stats import ElementStats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType
    from kurento_client.core.media_latency_stat import MediaLatencyStat


class EndpointStats(ElementStats):
    """A dictionary that represents the stats gathered in the endpoint element."""

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, input_latency: list[MediaLatencyStat], e2_elatency: list[MediaLatencyStat]) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis, input_latency=input_latency)
        self.e2_elatency: list[MediaLatencyStat] = e2_elatency

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['E2ELatency'] = self.e2_elatency
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> EndpointStats:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis'),
            input_latency=data.get('inputLatency'),
            e2_elatency=data.get('E2ELatency')
        )

