# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.rtc_stats import RTCStats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType


class RTCMediaStreamStats(RTCStats):
    """Statistics related to the media stream."""

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, stream_identifier: str, track_ids: list[str]) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis)
        self.stream_identifier: str = stream_identifier
        self.track_ids: list[str] = track_ids

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['streamIdentifier'] = self.stream_identifier
        result['trackIds'] = self.track_ids
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RTCMediaStreamStats:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis'),
            stream_identifier=data.get('streamIdentifier'),
            track_ids=data.get('trackIds')
        )

