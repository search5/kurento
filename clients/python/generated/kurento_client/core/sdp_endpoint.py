# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.session_endpoint import SessionEndpoint

if TYPE_CHECKING:
    from kurento_client.core.offer_options import OfferOptions


class SdpEndpoint(SessionEndpoint):
    """Interface implemented by Endpoints that require an SDP Offer/Answer negotiation in order to configure a media session. Functionality provided by this API:

    - Generate SDP offers.

    - Process SDP offers.

    - Configure SDP related params.
    """

    async def get_max_audio_recv_bandwidth(self) -> int:
        """Get """
        return await self._invoke('getMaxAudioRecvBandwidth')

    async def set_max_audio_recv_bandwidth(self, max_audio_recv_bandwidth: int) -> None:
        """Set """
        await self._invoke('setMaxAudioRecvBandwidth', {'maxAudioRecvBandwidth': max_audio_recv_bandwidth})

    async def get_max_video_recv_bandwidth(self) -> int:
        """Get """
        return await self._invoke('getMaxVideoRecvBandwidth')

    async def set_max_video_recv_bandwidth(self, max_video_recv_bandwidth: int) -> None:
        """Set """
        await self._invoke('setMaxVideoRecvBandwidth', {'maxVideoRecvBandwidth': max_video_recv_bandwidth})

    async def generate_offer(self, options: Optional[OfferOptions] = None) -> str:
        """Generates an SDP offer with media capabilities of the Endpoint. Throws:

        - SDP_END_POINT_ALREADY_NEGOTIATED If the endpoint is already negotiated.

        - SDP_END_POINT_GENERATE_OFFER_ERROR if the generated offer is empty. This is most likely due to an internal error.
        :param options: An ``OfferOptions`` providing options requested for the offer.
        :returns: The SDP offer.
        """
        params: dict[str, Any] = {}
        if options is not None:
            params['options'] = options
        return await self._invoke('generateOffer', params)

    async def process_offer(self, offer: str) -> str:
        """Processes SDP offer of the remote peer, and generates an SDP answer based on the endpoint's capabilities. If no matching capabilities are found, the SDP will contain no codecs. Throws:

        - SDP_PARSE_ERROR If the offer is empty or has errors.

        - SDP_END_POINT_ALREADY_NEGOTIATED If the endpoint is already negotiated.

        - SDP_END_POINT_PROCESS_OFFER_ERROR if the generated offer is empty. This is most likely due to an internal error.
        :param offer: SessionSpec offer from the remote User Agent
        :returns: The chosen configuration from the ones stated in the SDP offer.
        """
        params: dict[str, Any] = {}
        params['offer'] = offer
        return await self._invoke('processOffer', params)

    async def process_answer(self, answer: str) -> str:
        """Generates an SDP offer with media capabilities of the Endpoint. Throws:

        - SDP_PARSE_ERROR If the offer is empty or has errors.

        - SDP_END_POINT_ALREADY_NEGOTIATED If the endpoint is already negotiated.

        - SDP_END_POINT_PROCESS_ANSWER_ERROR if the result of processing the answer is an empty string. This is most likely due to an internal error.

        - SDP_END_POINT_NOT_OFFER_GENERATED If the method is invoked before the generateOffer method.
        :param answer: SessionSpec answer from the remote User Agent
        :returns: Updated SDP offer, based on the answer received.
        """
        params: dict[str, Any] = {}
        params['answer'] = answer
        return await self._invoke('processAnswer', params)

    async def get_local_session_descriptor(self) -> str:
        """Returns the local SDP.

        - No offer has been generated: returns null.

        - Offer has been generated: returns the SDP offer.

        - Offer has been generated and answer processed: returns the agreed SDP.
        :returns: The last agreed SessionSpec.
        """
        return await self._invoke('getLocalSessionDescriptor')

    async def get_remote_session_descriptor(self) -> str:
        """This method returns the remote SDP. If the negotiation process is not complete, it will return NULL.
        :returns: The last agreed User Agent session description.
        """
        return await self._invoke('getRemoteSessionDescriptor')

