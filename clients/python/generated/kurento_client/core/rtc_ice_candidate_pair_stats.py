# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from kurento_client.core.rtc_stats import RTCStats
if TYPE_CHECKING:
    from kurento_client.core.stats_type import StatsType
    from kurento_client.core.rtc_stats_ice_candidate_pair_state import RTCStatsIceCandidatePairState


class RTCIceCandidatePairStats(RTCStats):

    def __init__(self, id: str, type: StatsType, timestamp_millis: int, transport_id: str, local_candidate_id: str, remote_candidate_id: str, state: RTCStatsIceCandidatePairState, priority: int, nominated: bool, writable: bool, readable: bool, bytes_sent: int, bytes_received: int, round_trip_time: float, available_outgoing_bitrate: float, available_incoming_bitrate: float) -> None:
        super().__init__(id=id, type=type, timestamp_millis=timestamp_millis)
        self.transport_id: str = transport_id
        self.local_candidate_id: str = local_candidate_id
        self.remote_candidate_id: str = remote_candidate_id
        self.state: RTCStatsIceCandidatePairState = state
        self.priority: int = priority
        self.nominated: bool = nominated
        self.writable: bool = writable
        self.readable: bool = readable
        self.bytes_sent: int = bytes_sent
        self.bytes_received: int = bytes_received
        self.round_trip_time: float = round_trip_time
        self.available_outgoing_bitrate: float = available_outgoing_bitrate
        self.available_incoming_bitrate: float = available_incoming_bitrate

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result.update(super().to_dict())
        result['transportId'] = self.transport_id
        result['localCandidateId'] = self.local_candidate_id
        result['remoteCandidateId'] = self.remote_candidate_id
        result['state'] = self.state
        result['priority'] = self.priority
        result['nominated'] = self.nominated
        result['writable'] = self.writable
        result['readable'] = self.readable
        result['bytesSent'] = self.bytes_sent
        result['bytesReceived'] = self.bytes_received
        result['roundTripTime'] = self.round_trip_time
        result['availableOutgoingBitrate'] = self.available_outgoing_bitrate
        result['availableIncomingBitrate'] = self.available_incoming_bitrate
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RTCIceCandidatePairStats:
        return cls(
            id=data.get('id'),
            type=data.get('type'),
            timestamp_millis=data.get('timestampMillis'),
            transport_id=data.get('transportId'),
            local_candidate_id=data.get('localCandidateId'),
            remote_candidate_id=data.get('remoteCandidateId'),
            state=data.get('state'),
            priority=data.get('priority'),
            nominated=data.get('nominated'),
            writable=data.get('writable'),
            readable=data.get('readable'),
            bytes_sent=data.get('bytesSent'),
            bytes_received=data.get('bytesReceived'),
            round_trip_time=data.get('roundTripTime'),
            available_outgoing_bitrate=data.get('availableOutgoingBitrate'),
            available_incoming_bitrate=data.get('availableIncomingBitrate')
        )

