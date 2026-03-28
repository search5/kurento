# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.rtcrtp_stream_stats import RTCRTPStreamStats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType


class RTCOutboundRTPStreamStats(RTCRTPStreamStats):
    """Statistics that represents the measurement metrics for the outgoing media stream."""

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, ssrc: str, associate_stats_id: str, is_remote: bool, media_track_id: str, transport_id: str, codec_id: str, fir_count: int, pli_count: int, nack_count: int, sli_count: int, remb: int, packets_lost: int, fraction_lost: float, packets_sent: int, bytes_sent: int, target_bitrate: float, round_trip_time: float) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis, ssrc=ssrc, associate_stats_id=associate_stats_id, is_remote=is_remote, media_track_id=media_track_id, transport_id=transport_id, codec_id=codec_id, fir_count=fir_count, pli_count=pli_count, nack_count=nack_count, sli_count=sli_count, remb=remb, packets_lost=packets_lost, fraction_lost=fraction_lost)
        self.packets_sent: int = packets_sent
        self.bytes_sent: int = bytes_sent
        self.target_bitrate: float = target_bitrate
        self.round_trip_time: float = round_trip_time

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['packetsSent'] = self.packets_sent
        result['bytesSent'] = self.bytes_sent
        result['targetBitrate'] = self.target_bitrate
        result['roundTripTime'] = self.round_trip_time
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RTCOutboundRTPStreamStats:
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
            packets_sent=data.get('packetsSent'),
            bytes_sent=data.get('bytesSent'),
            target_bitrate=data.get('targetBitrate'),
            round_trip_time=data.get('roundTripTime')
        )

