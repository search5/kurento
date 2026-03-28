# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.rtcrtp_stream_stats import RTCRTPStreamStats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType


class RTCInboundRTPStreamStats(RTCRTPStreamStats):
    """Statistics that represents the measurement metrics for the incoming media stream."""

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, ssrc: str, associate_stats_id: str, is_remote: bool, media_track_id: str, transport_id: str, codec_id: str, fir_count: int, pli_count: int, nack_count: int, sli_count: int, remb: int, packets_lost: int, fraction_lost: float, packets_received: int, bytes_received: int, jitter: float) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis, ssrc=ssrc, associate_stats_id=associate_stats_id, is_remote=is_remote, media_track_id=media_track_id, transport_id=transport_id, codec_id=codec_id, fir_count=fir_count, pli_count=pli_count, nack_count=nack_count, sli_count=sli_count, remb=remb, packets_lost=packets_lost, fraction_lost=fraction_lost)
        self.packets_received: int = packets_received
        self.bytes_received: int = bytes_received
        self.jitter: float = jitter

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['packetsReceived'] = self.packets_received
        result['bytesReceived'] = self.bytes_received
        result['jitter'] = self.jitter
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RTCInboundRTPStreamStats:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis'),
            ssrc=data.get('ssrc'),
            associate_stats_id=data.get('associateStatsId'),
            is_remote=data.get('isRemote'),
            media_track_id=data.get('mediaTrackId'),
            transport_id=data.get('transportId'),
            codec_id=data.get('codecId'),
            fir_count=data.get('firCount'),
            pli_count=data.get('pliCount'),
            nack_count=data.get('nackCount'),
            sli_count=data.get('sliCount'),
            remb=data.get('remb'),
            packets_lost=data.get('packetsLost'),
            fraction_lost=data.get('fractionLost'),
            packets_received=data.get('packetsReceived'),
            bytes_received=data.get('bytesReceived'),
            jitter=data.get('jitter')
        )

