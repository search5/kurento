# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional



class OfferOptions:
    """Used to customize the offer created by ``SdpEndpoint.generateOffer``."""

    def __init__(self, offer_to_receive_audio: Optional[bool] = None, offer_to_receive_video: Optional[bool] = None) -> None:
        self.offer_to_receive_audio: Optional[bool] = offer_to_receive_audio
        self.offer_to_receive_video: Optional[bool] = offer_to_receive_video

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        if self.offer_to_receive_audio is not None:
            result['offerToReceiveAudio'] = self.offer_to_receive_audio
        if self.offer_to_receive_video is not None:
            result['offerToReceiveVideo'] = self.offer_to_receive_video
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> OfferOptions:
        return cls(
            offer_to_receive_audio=data.get('offerToReceiveAudio'),
            offer_to_receive_video=data.get('offerToReceiveVideo')
        )

