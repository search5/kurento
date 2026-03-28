# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.rtc_stats import RTCStats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType


class RTCTransportStats(RTCStats):
    """Statistics related to RTC data channels."""

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, bytes_sent: int, bytes_received: int, rtcp_transport_stats_id: str, active_connection: bool, selected_candidate_pair_id: str, local_certificate_id: str, remote_certificate_id: str) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis)
        self.bytes_sent: int = bytes_sent
        self.bytes_received: int = bytes_received
        self.rtcp_transport_stats_id: str = rtcp_transport_stats_id
        self.active_connection: bool = active_connection
        self.selected_candidate_pair_id: str = selected_candidate_pair_id
        self.local_certificate_id: str = local_certificate_id
        self.remote_certificate_id: str = remote_certificate_id

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['bytesSent'] = self.bytes_sent
        result['bytesReceived'] = self.bytes_received
        result['rtcpTransportStatsId'] = self.rtcp_transport_stats_id
        result['activeConnection'] = self.active_connection
        result['selectedCandidatePairId'] = self.selected_candidate_pair_id
        result['localCertificateId'] = self.local_certificate_id
        result['remoteCertificateId'] = self.remote_certificate_id
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RTCTransportStats:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis'),
            bytes_sent=data.get('bytesSent'),
            bytes_received=data.get('bytesReceived'),
            rtcp_transport_stats_id=data.get('rtcpTransportStatsId'),
            active_connection=data.get('activeConnection'),
            selected_candidate_pair_id=data.get('selectedCandidatePairId'),
            local_certificate_id=data.get('localCertificateId'),
            remote_certificate_id=data.get('remoteCertificateId')
        )

