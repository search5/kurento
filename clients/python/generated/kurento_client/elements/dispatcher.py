# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.hub import Hub
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.core.hub_port import HubPort
    from kurento_client.core.media_pipeline import MediaPipeline


class Dispatcher(Hub):
    """A Hub that allows routing between arbitrary port pairs"""

    async def connect(self, source: HubPort, sink: HubPort) -> None:
        """Connects each corresponding MediaType of the given source port with the sink port.
        :param source: Source port to be connected
        :param sink: Sink port to be connected
        """
        params: dict[str, Any] = {}
        params['source'] = source
        params['sink'] = sink
        return await self._invoke('connect', params)


    class Builder(AbstractBuilder['Dispatcher']):
        """Creates a Builder for :class:`Dispatcher`."""

        def __init__(self, media_pipeline: MediaPipeline) -> None:
            super().__init__(Dispatcher, media_pipeline)
            self._props['mediaPipeline'] = media_pipeline

        async def build(self) -> Dispatcher:
            return await self._create()

