# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.hub import Hub
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.core.hub_port import HubPort
    from kurento_client.core.media_pipeline import MediaPipeline


class DispatcherOneToMany(Hub):
    """A Hub that sends a given source to all the connected sinks"""

    async def set_source(self, source: HubPort) -> None:
        """Sets the source port that will be connected to the sinks of every HubPort of the dispatcher
        :param source: source to be broadcasted
        """
        params: dict[str, Any] = {}
        params['source'] = source
        return await self._invoke('setSource', params)

    async def remove_source(self) -> None:
        """Remove the source port and stop the media pipeline."""
        return await self._invoke('removeSource')


    class Builder(AbstractBuilder['DispatcherOneToMany']):
        """Creates a Builder for :class:`DispatcherOneToMany`."""

        def __init__(self, media_pipeline: MediaPipeline) -> None:
            super().__init__(DispatcherOneToMany, media_pipeline)
            self._props['mediaPipeline'] = media_pipeline

        async def build(self) -> DispatcherOneToMany:
            return await self._create()

