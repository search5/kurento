# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.media_object import MediaObject

if TYPE_CHECKING:
    from kurento_client.core.media_type import MediaType
    from kurento_client.core.element_connection_data import ElementConnectionData
    from kurento_client.core.audio_caps import AudioCaps
    from kurento_client.core.video_caps import VideoCaps
    from kurento_client.core.gstreamer_dot_details import GstreamerDotDetails
    from kurento_client.core.stats import Stats
    from kurento_client.core.element_connected_event import ElementConnectedEvent
    from kurento_client.core.element_disconnected_event import ElementDisconnectedEvent
    from kurento_client.core.media_flow_out_state_changed_event import MediaFlowOutStateChangedEvent
    from kurento_client.core.media_flow_in_state_changed_event import MediaFlowInStateChangedEvent
    from kurento_client.core.media_transcoding_state_changed_event import MediaTranscodingStateChangedEvent


class MediaElement(MediaObject):
    """The basic building block of the media server, that can be interconnected inside a pipeline. A MediaElement is a module that encapsulates a specific media capability, and that is able to exchange media with other MediaElements through an internal element called **pad**. A pad can be defined as an input or output interface. Input pads are called sinks, and it's where the media elements receive media from other media elements. Output interfaces are called sources, and it's the pad used by the media element to feed media to other media elements. There can be only one sink pad per media element. On the other hand, the number of source pads is unconstrained. This means that a certain media element can receive media only from one element at a time, while it can send media to many others. Pads are created on demand, when the connect method is invoked. When two media elements are connected, one media pad is created for each type of media connected. For example, if you connect AUDIO and VIDEO between two media elements, each one will need to create two new pads: one for AUDIO and one for VIDEO. When media elements are connected, it can be the case that the encoding required in both input and output pads is not the same, and thus it needs to be transcoded. This is something that is handled transparently by the MediaElement internals, but such transcoding has a toll in the form of a higher CPU load, so connecting MediaElements that need media encoded in different formats is something to consider as a high load operation. The event `MediaTranscodingStateChanged` allows to inform the client application of whether media transcoding is being enabled or not inside any MediaElement object."""

    async def get_encoder_bitrate(self) -> int:
        """Get Target video bitrate for media transcoding."""
        return await self._invoke('getEncoderBitrate')

    async def set_encoder_bitrate(self, encoder_bitrate: int) -> None:
        """Set Target video bitrate for media transcoding."""
        await self._invoke('setEncoderBitrate', {'encoderBitrate': encoder_bitrate})

    async def get_min_encoder_bitrate(self) -> int:
        """Get Minimum video bitrate for media transcoding."""
        return await self._invoke('getMinEncoderBitrate')

    async def set_min_encoder_bitrate(self, min_encoder_bitrate: int) -> None:
        """Set Minimum video bitrate for media transcoding."""
        await self._invoke('setMinEncoderBitrate', {'minEncoderBitrate': min_encoder_bitrate})

    async def get_max_encoder_bitrate(self) -> int:
        """Get Maximum video bitrate for media transcoding."""
        return await self._invoke('getMaxEncoderBitrate')

    async def set_max_encoder_bitrate(self, max_encoder_bitrate: int) -> None:
        """Set Maximum video bitrate for media transcoding."""
        await self._invoke('setMaxEncoderBitrate', {'maxEncoderBitrate': max_encoder_bitrate})

    async def get_source_connections(self, media_type: Optional[MediaType] = None, description: Optional[str] = None) -> list[ElementConnectionData]:
        """Gets information about the sink pads of this media element. Since sink pads are the interface through which a media element gets it's media, whatever is connected to an element's sink pad is formally a source of media. Media can be filtered by type, or by the description given to the pad though which both elements are connected.
        :param media_type: One of MediaType#AUDIO, MediaType#VIDEO or MediaType#DATA
        :param description: A textual description of the media source. Currently not used, aimed mainly for MediaType#DATA sources
        :returns: A list of the connections information that are sending media to this element. The list will be empty if no sources are found.
        """
        params: dict[str, Any] = {}
        if media_type is not None:
            params['mediaType'] = media_type
        if description is not None:
            params['description'] = description
        return await self._invoke('getSourceConnections', params)

    async def get_sink_connections(self, media_type: Optional[MediaType] = None, description: Optional[str] = None) -> list[ElementConnectionData]:
        """Gets information about the source pads of this media element. Since source pads connect to other media element's sinks, this is formally the sink of media from the element's perspective. Media can be filtered by type, or by the description given to the pad though which both elements are connected.
        :param media_type: One of MediaType#AUDIO, MediaType#VIDEO or MediaType#DATA
        :param description: A textual description of the media source. Currently not used, aimed mainly for MediaType#DATA sources
        :returns: A list of the connections information that are receiving media from this element. The list will be empty if no sources are found.
        """
        params: dict[str, Any] = {}
        if media_type is not None:
            params['mediaType'] = media_type
        if description is not None:
            params['description'] = description
        return await self._invoke('getSinkConnections', params)

    async def connect(self, sink: MediaElement, media_type: Optional[MediaType] = None, source_media_description: Optional[str] = None, sink_media_description: Optional[str] = None) -> None:
        """Connects two elements, with the media flowing from left to right. The element that invokes the connect will be the source of media, creating one sink pad for each type of media connected. The element given as parameter to the method will be the sink, and it will create one sink pad per media type connected. If otherwise not specified, all types of media are connected by default (AUDIO, VIDEO and DATA). It is recommended to connect the specific types of media if not all of them will be used. For this purpose, the connect method can be invoked more than once on the same two elements, but with different media types. The connection is unidirectional. If a bidirectional connection is desired, the position of the media elements must be inverted. For instance, webrtc1.connect(webrtc2) is connecting webrtc1 as source of webrtc2. In order to create a WebRTC one-2one conversation, the user would need to specify the connection on the other direction with webrtc2.connect(webrtc1). Even though one media element can have one sink pad per type of media, only one media element can be connected to another at a given time. If a media element is connected to another, the former will become the source of the sink media element, regardless whether there was another element connected or not.
        :param sink: the target MediaElement that will receive media
        :param media_type: the MediaType of the pads that will be connected
        :param source_media_description: A textual description of the media source. Currently not used, aimed mainly for MediaType#DATA sources
        :param sink_media_description: A textual description of the media source. Currently not used, aimed mainly for MediaType#DATA sources
        """
        params: dict[str, Any] = {}
        params['sink'] = sink
        if media_type is not None:
            params['mediaType'] = media_type
        if source_media_description is not None:
            params['sourceMediaDescription'] = source_media_description
        if sink_media_description is not None:
            params['sinkMediaDescription'] = sink_media_description
        return await self._invoke('connect', params)

    async def disconnect(self, sink: MediaElement, media_type: Optional[MediaType] = None, source_media_description: Optional[str] = None, sink_media_description: Optional[str] = None) -> None:
        """Disconnects two media elements. This will release the source pads of the source media element, and the sink pads of the sink media element.
        :param sink: the target MediaElement that will stop receiving media
        :param media_type: the MediaType of the pads that will be connected
        :param source_media_description: A textual description of the media source. Currently not used, aimed mainly for MediaType#DATA sources
        :param sink_media_description: A textual description of the media source. Currently not used, aimed mainly for MediaType#DATA sources
        """
        params: dict[str, Any] = {}
        params['sink'] = sink
        if media_type is not None:
            params['mediaType'] = media_type
        if source_media_description is not None:
            params['sourceMediaDescription'] = source_media_description
        if sink_media_description is not None:
            params['sinkMediaDescription'] = sink_media_description
        return await self._invoke('disconnect', params)

    async def set_audio_format(self, caps: AudioCaps) -> None:
        """Set the type of data for the audio stream. MediaElements that do not support configuration of audio capabilities will throw a MEDIA_OBJECT_ILLEGAL_PARAM_ERROR exception. NOTE: This method is not implemented yet by the Media Server to do anything useful.
        :param caps: The format for the stream of audio
        """
        params: dict[str, Any] = {}
        params['caps'] = caps
        return await self._invoke('setAudioFormat', params)

    async def set_video_format(self, caps: VideoCaps) -> None:
        """Set the type of data for the video stream. MediaElements that do not support configuration of video capabilities will throw a MEDIA_OBJECT_ILLEGAL_PARAM_ERROR exception NOTE: This method is not implemented yet by the Media Server to do anything useful.
        :param caps: The format for the stream of video
        """
        params: dict[str, Any] = {}
        params['caps'] = caps
        return await self._invoke('setVideoFormat', params)

    async def dump_gstreamer_dot(self, details: Optional[GstreamerDotDetails] = None) -> None:
        """If GST_DEBUG_DUMP_DOT_DIR  environment variable is defined dumps in that directoy a file with the GStreamer dot of the Media Element. The element can be queried for certain type of data:

        - SHOW_ALL: default value

        - SHOW_CAPS_DETAILS

        - SHOW_FULL_PARAMS

        - SHOW_MEDIA_TYPE

        - SHOW_NON_DEFAULT_PARAMS

        - SHOW_STATES

        - SHOW_VERBOSE
        :param details: Details of graph
        """
        params: dict[str, Any] = {}
        if details is not None:
            params['details'] = details
        return await self._invoke('dumpGstreamerDot', params)

    async def get_gstreamer_dot(self, details: Optional[GstreamerDotDetails] = None) -> str:
        """Return a .dot file describing the topology of the media element. The element can be queried for certain type of data:

        - SHOW_ALL: default value

        - SHOW_CAPS_DETAILS

        - SHOW_FULL_PARAMS

        - SHOW_MEDIA_TYPE

        - SHOW_NON_DEFAULT_PARAMS

        - SHOW_STATES

        - SHOW_VERBOSE
        :param details: Details of graph
        :returns: The dot graph.
        """
        params: dict[str, Any] = {}
        if details is not None:
            params['details'] = details
        return await self._invoke('getGstreamerDot', params)

    async def get_stats(self, media_type: Optional[MediaType] = None) -> dict[str, Stats]:
        """Gets the statistics related to an endpoint. If no media type is specified, it returns statistics for all available types.
        :param media_type: One of MediaType#AUDIO or MediaType#VIDEO
        :returns: Delivers a successful result in the form of a RTC stats report. A RTC stats report represents a map between strings, identifying the inspected objects (RTCStats.id), and their corresponding RTCStats objects.
        """
        params: dict[str, Any] = {}
        if media_type is not None:
            params['mediaType'] = media_type
        return await self._invoke('getStats', params)

    async def is_media_flowing_in(self, media_type: MediaType, sink_media_description: Optional[str] = None) -> bool:
        """This method indicates whether the media element is receiving media of a certain type. The media sink pad can be identified individually, if needed. It is only supported for AUDIO and VIDEO types, raising a MEDIA_OBJECT_ILLEGAL_PARAM_ERROR otherwise. If the pad indicated does not exist, if will return false.
        :param media_type: One of MediaType#AUDIO or MediaType#VIDEO
        :param sink_media_description: Description of the sink
        :returns: TRUE if there is media, FALSE in other case.
        """
        params: dict[str, Any] = {}
        params['mediaType'] = media_type
        if sink_media_description is not None:
            params['sinkMediaDescription'] = sink_media_description
        return await self._invoke('isMediaFlowingIn', params)

    async def is_media_flowing_out(self, media_type: MediaType, source_media_description: Optional[str] = None) -> bool:
        """This method indicates whether the media element is emitting media of a certain type. The media source pad can be identified individually, if needed. It is only supported for AUDIO and VIDEO types, raising a MEDIA_OBJECT_ILLEGAL_PARAM_ERROR otherwise. If the pad indicated does not exist, if will return false.
        :param media_type: One of MediaType#AUDIO or MediaType#VIDEO
        :param source_media_description: Description of the source
        :returns: TRUE if there is media, FALSE in other case.
        """
        params: dict[str, Any] = {}
        params['mediaType'] = media_type
        if source_media_description is not None:
            params['sourceMediaDescription'] = source_media_description
        return await self._invoke('isMediaFlowingOut', params)

    async def is_media_transcoding(self, media_type: MediaType, bin_name: Optional[str] = None) -> bool:
        """Indicates whether this media element is actively transcoding between input and output pads. This operation is only supported for AUDIO and VIDEO media types, raising a MEDIA_OBJECT_ILLEGAL_PARAM_ERROR otherwise. The internal GStreamer processing bin can be indicated, if needed; if the bin doesn't exist, the return value will be FALSE.
        :param media_type: One of MediaType#AUDIO or MediaType#VIDEO
        :param bin_name: Internal name of the processing bin, as previously given by ``MediaTranscodingStateChanged``.
        :returns: TRUE if media is being transcoded, FALSE otherwise.
        """
        params: dict[str, Any] = {}
        params['mediaType'] = media_type
        if bin_name is not None:
            params['binName'] = bin_name
        return await self._invoke('isMediaTranscoding', params)

    async def add_element_connected_listener(
        self,
        listener: Callable[[ElementConnectedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`ElementConnectedEvent`.

        :param listener: Callable invoked on each :class:`ElementConnectedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('ElementConnected', listener)

    async def remove_element_connected_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`ElementConnectedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_element_connected_listener`.
        """
        await self._unsubscribe(subscription_id)

    async def add_element_disconnected_listener(
        self,
        listener: Callable[[ElementDisconnectedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`ElementDisconnectedEvent`.

        :param listener: Callable invoked on each :class:`ElementDisconnectedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('ElementDisconnected', listener)

    async def remove_element_disconnected_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`ElementDisconnectedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_element_disconnected_listener`.
        """
        await self._unsubscribe(subscription_id)

    async def add_media_flow_out_state_changed_listener(
        self,
        listener: Callable[[MediaFlowOutStateChangedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`MediaFlowOutStateChangedEvent`.

        :param listener: Callable invoked on each :class:`MediaFlowOutStateChangedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('MediaFlowOutStateChanged', listener)

    async def remove_media_flow_out_state_changed_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`MediaFlowOutStateChangedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_media_flow_out_state_changed_listener`.
        """
        await self._unsubscribe(subscription_id)

    async def add_media_flow_in_state_changed_listener(
        self,
        listener: Callable[[MediaFlowInStateChangedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`MediaFlowInStateChangedEvent`.

        :param listener: Callable invoked on each :class:`MediaFlowInStateChangedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('MediaFlowInStateChanged', listener)

    async def remove_media_flow_in_state_changed_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`MediaFlowInStateChangedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_media_flow_in_state_changed_listener`.
        """
        await self._unsubscribe(subscription_id)

    async def add_media_transcoding_state_changed_listener(
        self,
        listener: Callable[[MediaTranscodingStateChangedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`MediaTranscodingStateChangedEvent`.

        :param listener: Callable invoked on each :class:`MediaTranscodingStateChangedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('MediaTranscodingStateChanged', listener)

    async def remove_media_transcoding_state_changed_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`MediaTranscodingStateChangedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_media_transcoding_state_changed_listener`.
        """
        await self._unsubscribe(subscription_id)

