# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.rtc_stats import RTCStats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType


class RTCRTPStreamStats(RTCStats):
    """Statistics for the RTP stream"""

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, ssrc: str, associate_stats_id: str, is_remote: bool, media_track_id: str, transport_id: str, codec_id: str, fir_count: int, pli_count: int, nack_count: int, sli_count: int, remb: int, packets_lost: int, fraction_lost: float) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis)
        self.ssrc: str = ssrc
        self.associate_stats_id: str = associate_stats_id
        self.is_remote: bool = is_remote
        self.media_track_id: str = media_track_id
        self.transport_id: str = transport_id
        self.codec_id: str = codec_id
        self.fir_count: int = fir_count
        self.pli_count: int = pli_count
        self.nack_count: int = nack_count
        self.sli_count: int = sli_count
        self.remb: int = remb
        self.packets_lost: int = packets_lost
        self.fraction_lost: float = fraction_lost

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['ssrc'] = self.ssrc
        result['associateStatsId'] = self.associate_stats_id
        result['isRemote'] = self.is_remote
        result['mediaTrackId'] = self.media_track_id
        result['transportId'] = self.transport_id
        result['codecId'] = self.codec_id
        result['firCount'] = self.fir_count
        result['pliCount'] = self.pli_count
        result['nackCount'] = self.nack_count
        result['sliCount'] = self.sli_count
        result['remb'] = self.remb
        result['packetsLost'] = self.packets_lost
        result['fractionLost'] = self.fraction_lost
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RTCRTPStreamStats:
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
            fraction_lost=data.get('fractionLost')
        )

