# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.filter import Filter
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.core.media_pipeline import MediaPipeline
    from kurento_client.filters.code_found_event import CodeFoundEvent


class ZBarFilter(Filter):
    """This filter detects QR codes in a video feed. When a code is found, the filter raises a CodeFound event."""

    async def add_code_found_listener(
        self,
        listener: Callable[[CodeFoundEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`CodeFoundEvent`.

        :param listener: Callable invoked on each :class:`CodeFoundEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('CodeFound', listener)

    async def remove_code_found_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`CodeFoundEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_code_found_listener`.
        """
        await self._unsubscribe(subscription_id)


    class Builder(AbstractBuilder['ZBarFilter']):
        """Creates a Builder for :class:`ZBarFilter`."""

        def __init__(self, media_pipeline: MediaPipeline) -> None:
            super().__init__(ZBarFilter, media_pipeline)
            self._props['mediaPipeline'] = media_pipeline

        async def build(self) -> ZBarFilter:
            return await self._create()

