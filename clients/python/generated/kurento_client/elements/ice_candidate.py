# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional



class IceCandidate:
    """IceCandidate representation based on ``RTCIceCandidate`` interface. @see ice candidate interface (https://www.w3.org/TR/2018/CR-webrtc-20180927/#rtcicecandidate-interface)"""

    def __init__(self, candidate: str, sdp_mid: str, sdp_mline_index: int) -> None:
        self.candidate: str = candidate
        self.sdp_mid: str = sdp_mid
        self.sdp_mline_index: int = sdp_mline_index

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['candidate'] = self.candidate
        result['sdpMid'] = self.sdp_mid
        result['sdpMLineIndex'] = self.sdp_mline_index
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IceCandidate:
        return cls(
            candidate=data.get('candidate'),
            sdp_mid=data.get('sdpMid'),
            sdp_mline_index=data.get('sdpMLineIndex')
        )

