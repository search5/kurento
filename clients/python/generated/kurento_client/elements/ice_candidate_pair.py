# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional



class IceCandidatePair:
    """The ICE candidate pair used by the ICE library, for a certain stream."""

    def __init__(self, stream_id: str, component_id: int, local_candidate: str, remote_candidate: str) -> None:
        self.stream_id: str = stream_id
        self.component_id: int = component_id
        self.local_candidate: str = local_candidate
        self.remote_candidate: str = remote_candidate

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['streamId'] = self.stream_id
        result['componentId'] = self.component_id
        result['localCandidate'] = self.local_candidate
        result['remoteCandidate'] = self.remote_candidate
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IceCandidatePair:
        return cls(
            stream_id=data.get('streamId'),
            component_id=data.get('componentId'),
            local_candidate=data.get('localCandidate'),
            remote_candidate=data.get('remoteCandidate')
        )

