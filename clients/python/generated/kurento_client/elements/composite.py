# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.hub import Hub
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.core.media_pipeline import MediaPipeline


class Composite(Hub):
    """A Hub that mixes the MediaType#AUDIO stream of its connected sources and constructs a grid with the MediaType#VIDEO streams of its connected sources into its sink"""


    class Builder(AbstractBuilder['Composite']):
        """Creates a Builder for :class:`Composite`."""

        def __init__(self, media_pipeline: MediaPipeline) -> None:
            super().__init__(Composite, media_pipeline)
            self._props['mediaPipeline'] = media_pipeline

        def with_width(self, width: int) -> Composite.Builder:
            """Sets a value for ``width`` in Builder for :class:`Composite`."""
            self._props['width'] = width
            return self

        def with_height(self, height: int) -> Composite.Builder:
            """Sets a value for ``height`` in Builder for :class:`Composite`."""
            self._props['height'] = height
            return self

        def with_framerate(self, framerate: int) -> Composite.Builder:
            """Sets a value for ``framerate`` in Builder for :class:`Composite`."""
            self._props['framerate'] = framerate
            return self

        async def build(self) -> Composite:
            return await self._create()

