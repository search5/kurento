# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.rtc_stats import RTCStats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType


class RTCPeerConnectionStats(RTCStats):
    """Statistics related to the peer connection."""

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, data_channels_opened: int, data_channels_closed: int) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis)
        self.data_channels_opened: int = data_channels_opened
        self.data_channels_closed: int = data_channels_closed

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['dataChannelsOpened'] = self.data_channels_opened
        result['dataChannelsClosed'] = self.data_channels_closed
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RTCPeerConnectionStats:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis'),
            data_channels_opened=data.get('dataChannelsOpened'),
            data_channels_closed=data.get('dataChannelsClosed')
        )

