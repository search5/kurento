# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.media_element import MediaElement
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.core.media_pipeline import MediaPipeline


class PassThrough(MediaElement):
    """This MediaElement that just passes media through"""


    class Builder(AbstractBuilder['PassThrough']):
        """Creates a Builder for :class:`PassThrough`."""

        def __init__(self, media_pipeline: MediaPipeline) -> None:
            super().__init__(PassThrough, media_pipeline)
            self._props['mediaPipeline'] = media_pipeline

        async def build(self) -> PassThrough:
            return await self._create()

