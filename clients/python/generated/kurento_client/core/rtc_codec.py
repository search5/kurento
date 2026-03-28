# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.rtc_stats import RTCStats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType


class RTCCodec(RTCStats):
    """RTC codec statistics"""

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, payload_type: int, codec: str, clock_rate: int, channels: int, parameters: str) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis)
        self.payload_type: int = payload_type
        self.codec: str = codec
        self.clock_rate: int = clock_rate
        self.channels: int = channels
        self.parameters: str = parameters

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['payloadType'] = self.payload_type
        result['codec'] = self.codec
        result['clockRate'] = self.clock_rate
        result['channels'] = self.channels
        result['parameters'] = self.parameters
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RTCCodec:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis'),
            payload_type=data.get('payloadType'),
            codec=data.get('codec'),
            clock_rate=data.get('clockRate'),
            channels=data.get('channels'),
            parameters=data.get('parameters')
        )

