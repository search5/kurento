# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.rtc_stats import RTCStats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType
    from kurento_client.core.rtc_stats_ice_candidate_type import RTCStatsIceCandidateType


class RTCIceCandidateAttributes(RTCStats):

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, ip_address: str, port_number: int, transport: str, candidate_type: RTCStatsIceCandidateType, priority: int, address_source_url: str) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis)
        self.ip_address: str = ip_address
        self.port_number: int = port_number
        self.transport: str = transport
        self.candidate_type: RTCStatsIceCandidateType = candidate_type
        self.priority: int = priority
        self.address_source_url: str = address_source_url

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['ipAddress'] = self.ip_address
        result['portNumber'] = self.port_number
        result['transport'] = self.transport
        result['candidateType'] = self.candidate_type
        result['priority'] = self.priority
        result['addressSourceUrl'] = self.address_source_url
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RTCIceCandidateAttributes:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis'),
            ip_address=data.get('ipAddress'),
            port_number=data.get('portNumber'),
            transport=data.get('transport'),
            candidate_type=data.get('candidateType'),
            priority=data.get('priority'),
            address_source_url=data.get('addressSourceUrl')
        )

