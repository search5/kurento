# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.sdp_endpoint import SdpEndpoint

if TYPE_CHECKING:
    from kurento_client.core.media_state import MediaState
    from kurento_client.core.connection_state import ConnectionState
    from kurento_client.core.remb_params import RembParams
    from kurento_client.core.media_state_changed_event import MediaStateChangedEvent
    from kurento_client.core.connection_state_changed_event import ConnectionStateChangedEvent


class BaseRtpEndpoint(SdpEndpoint):
    """Base class for the implementation of RTP-based communication endpoints. All endpoints that rely on the RTP protocol, like the RtpEndpoint or the WebRtcEndpoint, inherit from this class. This endpoint provides information about the Connection state and the Media state, which can be consulted at any time through the getMediaState and the getConnectionState methods. It is also possible subscribe to events fired when these properties change:

    - **ConnectionStateChangedEvent**: This event is raised when the connection between two peers changes. It can have two values:

      - CONNECTED

      - DISCONNECTED

    - **MediaStateChangedEvent**: This event provides information about the state of the underlying RTP session. Possible values are:

      - CONNECTED: There is an RTCP packet flow between peers.

      - DISCONNECTED: Either no RTCP packets have been received yet, or the remote peer has ended the RTP session with a ``BYE`` message, or at least 5 seconds have elapsed since the last RTCP packet was received.

    The standard definition of RTP (RFC 3550) describes a session as active whenever there is a maintained flow of RTCP control packets, regardless of whether there is actual media flowing through RTP data packets or not. The reasoning behind this is that, at any given moment, a participant of an RTP session might temporarily stop sending RTP data packets, but this wouldn't necessarily mean that the RTP session as a whole is finished; it maybe just means that the participant has some temporary issues but it will soon resume sending data. For this reason, that an RTP session has really finished is something that is considered only by the prolonged absence of RTCP control packets between participants. Since RTCP packets do not flow at a constant rate (for instance, minimizing a browser window with a WebRTC's ``RTCPeerConnection`` object might affect the sending interval), it is not possible to immediately detect their absence and assume that the RTP session has finished. Instead, there is a guard period of approximately **5 seconds** of missing RTCP packets before considering that the underlying RTP session is effectively finished, thus triggering a ``MediaStateChangedEvent = DISCONNECTED`` event. In other words, there is always a period during which there might be no media flowing, but this event hasn't been fired yet. Nevertheless, this is the most reliable and useful way of knowing what is the long-term, steady state of RTP media exchange. The ConnectionStateChangedEvent comes in contrast with more instantaneous events such as MediaElement's MediaFlowInStateChangedEvent and MediaFlowOutStateChangedEvent, which are triggered almost immediately after the RTP data packets stop flowing between RTP session participants. This makes the *MediaFlow* events a good way to know if participants are suffering from short-term intermittent connectivity issues, but they are not enough to know if the connectivity issues are just spurious network hiccups or are part of a more long-term disconnection problem.

    **Bitrate management** **Bandwidth control** for the video component of the media session is done here. **Note that the default *MaxVideoSendBandwidth* is a VERY conservative value, and leads to a low maximum video quality. Most applications will probably want to increase this to higher values such as 2000 kbps (2 Mbps).**

    - **Recv bandwidth**: Used to request a remote sender that its media bitrate is within the requested range.

      - **MinVideoRecvBandwidth**: Minimum inbound bitrate requested by this endpoint. Signaled to compatible WebRTC and RTP senders, as part of the REMB bandwidth estimation protocol.

        - Unit: kbps (kilobits per second).

        - Default: 0.

        - Note: The actual minimum value is 30 kbps, even if a lower value is set.

      - **MaxAudioRecvBandwidth** and **MaxVideoRecvBandwidth**: Maximum inbound bitrate requested by this endpoint. Signaled to compatible WebRTC and RTP senders as part of Kurento's REMB bandwidth estimations, and also as an SDP bitrate attribute (``b=AS:{value}``, see RFC 8866 Section 5.8. Bandwidth Information) in *sendrecv* and *recvonly* SDP Offers.

        - Unit: kbps (kilobits per second).

        - Default: 0 (unlimited).

    - **Send bandwidth**: Used to control bitrate of the outbound media stream sent to remote peers. It is important to keep in mind that outbound bitrate ultimately depends on network and remote peer capabilities.

      - **MinVideoSendBandwidth**: Minimum outbound bitrate sent by this endpoint.

        - Unit: kbps (kilobits per second).

        - Default: 100.

        - 0 = unlimited: the video bitrate will drop as needed, even to the lowest possible quality, which could make the video completely blurry and pixelated, but would adapt better to losses caused by network congestion.

      - **MaxVideoSendBandwidth**: Maximum outbound bitrate sent by this endpoint. Remote peers themselves might also announce a maximum bitrate as part of their REMB bandwidth estimations, and also as an SDP bitrate attribute (``b=AS:{value}``, see RFC 8866 Section 5.8. Bandwidth Information) in *sendrecv* and *recvonly* SDP Offers or Answers. Kurento will always give priority to bitrate limitations specified by remote peers, over internal configurations.

        - Unit: kbps (kilobits per second).

        - Default: 500.

        - 0 = unlimited: the video bitrate will grow until all the available network bandwidth is used by the stream. Note that this might have a bad effect if more than one stream is running (as all of them would try to raise the video bitrate indefinitely, until the network gets saturated).

      - **RembParams.rembOnConnect**: Initial local REMB bandwidth estimation that gets used when a new endpoint is connected. Only useful for connections that are compatible with the REMB bandwidth estimation protocol (such as most WebRTC peers).

    **All bandwidth control parameters must be set before the SDP negotiation takes place, and can't be modified afterwards.** Take into consideration that setting a too high upper limit for the output bandwidth can be a reason for the network connection to be congested quickly.
    """

    async def get_min_video_recv_bandwidth(self) -> int:
        """Get """
        return await self._invoke('getMinVideoRecvBandwidth')

    async def set_min_video_recv_bandwidth(self, min_video_recv_bandwidth: int) -> None:
        """Set """
        await self._invoke('setMinVideoRecvBandwidth', {'minVideoRecvBandwidth': min_video_recv_bandwidth})

    async def get_min_video_send_bandwidth(self) -> int:
        """Get """
        return await self._invoke('getMinVideoSendBandwidth')

    async def set_min_video_send_bandwidth(self, min_video_send_bandwidth: int) -> None:
        """Set """
        await self._invoke('setMinVideoSendBandwidth', {'minVideoSendBandwidth': min_video_send_bandwidth})

    async def get_max_video_send_bandwidth(self) -> int:
        """Get """
        return await self._invoke('getMaxVideoSendBandwidth')

    async def set_max_video_send_bandwidth(self, max_video_send_bandwidth: int) -> None:
        """Set """
        await self._invoke('setMaxVideoSendBandwidth', {'maxVideoSendBandwidth': max_video_send_bandwidth})

    async def get_media_state(self) -> MediaState:
        """Get Media flow state."""
        return await self._invoke('getMediaState')

    async def get_connection_state(self) -> ConnectionState:
        """Get Connection state."""
        return await self._invoke('getConnectionState')

    async def get_mtu(self) -> int:
        """Get Maximum Transmission Unit (MTU) used for RTP."""
        return await self._invoke('getMtu')

    async def set_mtu(self, mtu: int) -> None:
        """Set Maximum Transmission Unit (MTU) used for RTP."""
        await self._invoke('setMtu', {'mtu': mtu})

    async def get_remb_params(self) -> RembParams:
        """Get Advanced parameters to configure the congestion control algorithm."""
        return await self._invoke('getRembParams')

    async def set_remb_params(self, remb_params: RembParams) -> None:
        """Set Advanced parameters to configure the congestion control algorithm."""
        await self._invoke('setRembParams', {'rembParams': remb_params})

    async def request_keyframe(self) -> None:
        """Force sending a new keyframe request to the upstream elements in the Kurento Pipeline, towards the associated producer. Only valid for video consumers."""
        return await self._invoke('requestKeyframe')

    async def add_media_state_changed_listener(
        self,
        listener: Callable[[MediaStateChangedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`MediaStateChangedEvent`.

        :param listener: Callable invoked on each :class:`MediaStateChangedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('MediaStateChanged', listener)

    async def remove_media_state_changed_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`MediaStateChangedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_media_state_changed_listener`.
        """
        await self._unsubscribe(subscription_id)

    async def add_connection_state_changed_listener(
        self,
        listener: Callable[[ConnectionStateChangedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`ConnectionStateChangedEvent`.

        :param listener: Callable invoked on each :class:`ConnectionStateChangedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('ConnectionStateChanged', listener)

    async def remove_connection_state_changed_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`ConnectionStateChangedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_connection_state_changed_listener`.
        """
        await self._unsubscribe(subscription_id)

