# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.uri_endpoint import UriEndpoint
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.elements.video_info import VideoInfo
    from kurento_client.core.media_pipeline import MediaPipeline
    from kurento_client.elements.end_of_stream_event import EndOfStreamEvent


class PlayerEndpoint(UriEndpoint):
    """Retrieves content from external sources. PlayerEndpoint will access the given resource, read all available data, and inject it into Kurento. Once this is is done, the injected video or audio will be available for passing through any other Filter or Endpoint to which the PlayerEndpoint gets connected. The source can provide either seekable or non-seekable media; this will dictate whether the PlayerEndpoint is able (or not) to seek through the file, for example to jump to any given timestamp. The **Source URI** supports these formats:

    - File: A file path that will be read from the local file system. Example:

      - ``file:///path/to/file``

    - HTTP: Any file available in an HTTP server. Examples:

      - ``http(s)://host/path/to/file``

      - ``http(s)://username:password@host:port/path/to/file``

    - RTSP: Typically used to capture a feed from an IP Camera. Examples:

      - ``rtsp://host``

      - ``rtsp://username:password&#64;host:port/path/to/file?key=value&key=value``

    - **NOTE: Special characters must be URL-encoded (https://en.wikipedia.org/wiki/Query_string#URL_encoding) in ``username`` and ``password`` fields.**

    Note that **PlayerEndpoint requires read permissions to the source** ; otherwise, the media server won't be able to retrieve any data, and an ErrorEvent will be fired. Make sure your application subscribes to this event, otherwise troubleshooting issues will be difficult. The list of valid operations is:

    - **``play``** : Starts streaming media. If invoked after pause, it will resume playback.

    - **``stop``** : Stops streaming media. If play is invoked afterwards, the file will be streamed from the beginning.

    - **``pause``** : Pauses media streaming. Play must be invoked in order to resume playback.

    - **``seek``** : If the source supports seeking to a different time position, then the PlayerEndpoint can:

      - **``setPosition``** : Allows to set the position in the file.

      - **``getPosition``** : Returns the current position being streamed.

    **Events fired**

    - **EndOfStreamEvent**: If the file is streamed completely.
    """

    async def get_video_info(self) -> VideoInfo:
        """Get Returns info about the source being played"""
        return await self._invoke('getVideoInfo')

    async def get_element_gstreamer_dot(self) -> str:
        """Get Returns the GStreamer DOT string for this element's private pipeline"""
        return await self._invoke('getElementGstreamerDot')

    async def get_position(self) -> int:
        """Get Get or set the actual position of the video in ms. **Note** Setting the position only works for seekable videos"""
        return await self._invoke('getPosition')

    async def set_position(self, position: int) -> None:
        """Set Get or set the actual position of the video in ms. **Note** Setting the position only works for seekable videos"""
        await self._invoke('setPosition', {'position': position})

    async def play(self) -> None:
        """Starts reproducing the media, sending it to the MediaSource. If the endpoint has been connected to other endpoints, those will start receiving media."""
        return await self._invoke('play')

    async def add_end_of_stream_listener(
        self,
        listener: Callable[[EndOfStreamEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`EndOfStreamEvent`.

        :param listener: Callable invoked on each :class:`EndOfStreamEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('EndOfStream', listener)

    async def remove_end_of_stream_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`EndOfStreamEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_end_of_stream_listener`.
        """
        await self._unsubscribe(subscription_id)


    class Builder(AbstractBuilder['PlayerEndpoint']):
        """Creates a Builder for :class:`PlayerEndpoint`."""

        def __init__(self, media_pipeline: MediaPipeline, uri: str) -> None:
            super().__init__(PlayerEndpoint, media_pipeline)
            self._props['mediaPipeline'] = media_pipeline
            self._props['uri'] = uri

        def use_encoded_media(self) -> PlayerEndpoint.Builder:
            """Feed an encoded media as-is to the Media Pipeline, instead of first decoding it."""
            self._props['useEncodedMedia'] = True
            return self

        def with_network_cache(self, network_cache: int) -> PlayerEndpoint.Builder:
            """Sets a value for ``networkCache`` in Builder for :class:`PlayerEndpoint`."""
            self._props['networkCache'] = network_cache
            return self

        async def build(self) -> PlayerEndpoint:
            return await self._create()

