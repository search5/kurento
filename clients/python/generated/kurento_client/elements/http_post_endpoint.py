# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.elements.http_endpoint import HttpEndpoint
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.core.media_pipeline import MediaPipeline
    from kurento_client.elements.end_of_stream_event import EndOfStreamEvent


class HttpPostEndpoint(HttpEndpoint):
    """An HttpPostEndpoint contains SINK pads for AUDIO and VIDEO, which provide access to an HTTP file upload function This type of endpoint provide unidirectional communications. Its MediaSource are accessed through the HTTP POST method."""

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


    class Builder(AbstractBuilder['HttpPostEndpoint']):
        """Creates a Builder for :class:`HttpPostEndpoint`."""

        def __init__(self, media_pipeline: MediaPipeline) -> None:
            super().__init__(HttpPostEndpoint, media_pipeline)
            self._props['mediaPipeline'] = media_pipeline

        def with_disconnection_timeout(self, disconnection_timeout: int) -> HttpPostEndpoint.Builder:
            """Sets a value for ``disconnectionTimeout`` in Builder for :class:`HttpPostEndpoint`."""
            self._props['disconnectionTimeout'] = disconnection_timeout
            return self

        def use_encoded_media(self) -> HttpPostEndpoint.Builder:
            """Feed the input media as-is to the Media Pipeline, instead of first decoding it."""
            self._props['useEncodedMedia'] = True
            return self

        async def build(self) -> HttpPostEndpoint:
            return await self._create()

