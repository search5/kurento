# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.rtc_stats import RTCStats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType
    from kurento_client.core.rtc_data_channel_state import RTCDataChannelState


class RTCDataChannelStats(RTCStats):
    """Statistics related to RTC data channels."""

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, label: str, protocol: str, datachannelid: int, state: RTCDataChannelState, messages_sent: int, bytes_sent: int, messages_received: int, bytes_received: int) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis)
        self.label: str = label
        self.protocol: str = protocol
        self.datachannelid: int = datachannelid
        self.state: RTCDataChannelState = state
        self.messages_sent: int = messages_sent
        self.bytes_sent: int = bytes_sent
        self.messages_received: int = messages_received
        self.bytes_received: int = bytes_received

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['label'] = self.label
        result['protocol'] = self.protocol
        result['datachannelid'] = self.datachannelid
        result['state'] = self.state
        result['messagesSent'] = self.messages_sent
        result['bytesSent'] = self.bytes_sent
        result['messagesReceived'] = self.messages_received
        result['bytesReceived'] = self.bytes_received
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RTCDataChannelStats:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis'),
            label=data.get('label'),
            protocol=data.get('protocol'),
            datachannelid=data.get('datachannelid'),
            state=data.get('state'),
            messages_sent=data.get('messagesSent'),
            bytes_sent=data.get('bytesSent'),
            messages_received=data.get('messagesReceived'),
            bytes_received=data.get('bytesReceived')
        )

