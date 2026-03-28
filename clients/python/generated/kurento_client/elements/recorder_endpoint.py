# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.uri_endpoint import UriEndpoint
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.core.media_pipeline import MediaPipeline
    from kurento_client.elements.media_profile_spec_type import MediaProfileSpecType
    from kurento_client.elements.recording_event import RecordingEvent
    from kurento_client.elements.paused_event import PausedEvent
    from kurento_client.elements.stopped_event import StoppedEvent


class RecorderEndpoint(UriEndpoint):
    """Provides functionality to store media contents. RecorderEndpoint can store media into local files or send it to a remote network storage. When another MediaElement is connected to a RecorderEndpoint, the media coming from the former will be muxed into the selected recording format and stored in the designated location. These parameters must be provided to create a RecorderEndpoint, and they cannot be changed afterwards:

    - **Destination URI**, where media will be stored. These formats are supported:

      - File: A file path that will be written into the local file system. Example:

        - ``file:///path/to/file``

      - HTTP: A POST request will be used against a remote server. The server must support using the *chunked* encoding mode (HTTP header ``Transfer-Encoding: chunked``). Examples:

        - ``http(s)://host/path/to/file``

        - ``http(s)://username:password@host:port/path/to/file``

      - Relative URIs (with no schema) are supported. They are completed by prepending a default URI defined by property *defaultPath*. This property is defined in the configuration file */etc/kurento/modules/kurento/UriEndpoint.conf.ini*, and the default value is ``file:///var/lib/kurento/``

      - **NOTE: Special characters must be URL-encoded (https://en.wikipedia.org/wiki/Query_string#URL_encoding) in ``username`` and ``password`` fields.**

    - **Media Profile** (MediaProfileSpecType), which determines the video and audio encoding. See below for more details.

    - **EndOfStream** (optional), a parameter that dictates if the recording should be automatically stopped once the EOS event is detected.

    Note that **RecorderEndpoint requires write permissions to the destination** ; otherwise, the media server won't be able to store any information, and an ErrorEvent will be fired. Make sure your application subscribes to this event, otherwise troubleshooting issues will be difficult.

    - To write local files (if you use ``file://``), the system user that is owner of the media server process needs to have write permissions for the requested path. By default, this user is named '``kurento``'.

    - To record through HTTP, the remote server must be accessible through the network, and also have the correct write permissions for the destination path.

    Recording will start as soon as the user invokes the ``record()`` method. The recorder will then store, in the location indicated, the media that the source is sending to the endpoint. If no media is being received, or no endpoint has been connected, then the destination will be empty. The recorder starts storing information into the file as soon as it gets it. **Recording must be stopped** when no more data should be stored. This is done with the ``stopAndWait()`` method, which blocks and returns only after all the information was stored correctly. The source endpoint can be hot-swapped while the recording is taking place. The recorded file will then contain different feeds. When switching video sources, if the new video has different size, the recorder will retain the size of the previous source. If the source is disconnected, the last frame recorded will be shown for the duration of the disconnection, or until the recording is stopped. **NOTE: It is recommended to start recording only after media arrives.** For this, you may use the ``MediaFlowInStateChanged`` and ``MediaFlowOutStateChanged`` events of your endpoints, and synchronize the recording with the moment media comes into the Recorder. **WARNING: All connected media types must be flowing to the RecorderEndpoint.** If you used the default ``connect()`` method, it will assume both AUDIO and VIDEO. Failing to provide both kinds of media will result in the RecorderEndpoint creating an empty file and buffering indefinitely; the recorder waits until all kinds of media start arriving, in order to synchronize them appropriately. For audio-only or video-only recordings, make sure to use the correct, media-specific variant of the ``connect()`` method. For example:

    - When a web browser's video arrives to Kurento via WebRTC, your WebRtcEndpoint will emit a ``MediaFlowOutStateChanged`` event.

    - When video starts flowing from the WebRtcEndpoint to the RecorderEndpoint, the RecorderEndpoint will emit a ``MediaFlowInStateChanged`` event. You should start recording at this point.

    - You should only start recording when RecorderEndpoint has notified a ``MediaFlowInStateChanged`` for ALL streams. So, if you record AUDIO+VIDEO, your application must receive a ``MediaFlowInStateChanged`` event for audio, and another ``MediaFlowInStateChanged`` event for video.
    """

    async def record(self) -> None:
        """Starts storing media received through the sink pad."""
        return await self._invoke('record')

    async def stop_and_wait(self) -> None:
        """Stops recording and does not return until all the content has been written to the selected uri. This can cause timeouts on some clients if there is too much content to write, or the transport is slow"""
        return await self._invoke('stopAndWait')

    async def add_recording_listener(
        self,
        listener: Callable[[RecordingEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`RecordingEvent`.

        :param listener: Callable invoked on each :class:`RecordingEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('Recording', listener)

    async def remove_recording_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`RecordingEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_recording_listener`.
        """
        await self._unsubscribe(subscription_id)

    async def add_paused_listener(
        self,
        listener: Callable[[PausedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`PausedEvent`.

        :param listener: Callable invoked on each :class:`PausedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('Paused', listener)

    async def remove_paused_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`PausedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_paused_listener`.
        """
        await self._unsubscribe(subscription_id)

    async def add_stopped_listener(
        self,
        listener: Callable[[StoppedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`StoppedEvent`.

        :param listener: Callable invoked on each :class:`StoppedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('Stopped', listener)

    async def remove_stopped_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`StoppedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_stopped_listener`.
        """
        await self._unsubscribe(subscription_id)


    class Builder(AbstractBuilder['RecorderEndpoint']):
        """Creates a Builder for :class:`RecorderEndpoint`."""

        def __init__(self, media_pipeline: MediaPipeline, uri: str) -> None:
            super().__init__(RecorderEndpoint, media_pipeline)
            self._props['mediaPipeline'] = media_pipeline
            self._props['uri'] = uri

        def with_media_profile(self, media_profile: MediaProfileSpecType) -> RecorderEndpoint.Builder:
            """Sets a value for ``mediaProfile`` in Builder for :class:`RecorderEndpoint`."""
            self._props['mediaProfile'] = media_profile
            return self

        def stop_on_end_of_stream(self) -> RecorderEndpoint.Builder:
            """Forces the recorder endpoint to finish processing data when an End Of Stream (EOS) is detected in the stream"""
            self._props['stopOnEndOfStream'] = True
            return self

        async def build(self) -> RecorderEndpoint:
            return await self._create()

