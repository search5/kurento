# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.hub import Hub
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.core.media_type import MediaType
    from kurento_client.core.hub_port import HubPort
    from kurento_client.core.media_pipeline import MediaPipeline


class Mixer(Hub):
    """A Hub that allows routing of video between arbitrary port pairs and mixing of audio among several ports"""

    async def connect(self, media: MediaType, source: HubPort, sink: HubPort) -> None:
        """Connects each corresponding MediaType of the given source port with the sink port.
        :param media: The sort of media stream to be connected
        :param source: Source port to be connected
        :param sink: Sink port to be connected
        """
        params: dict[str, Any] = {}
        params['media'] = media
        params['source'] = source
        params['sink'] = sink
        return await self._invoke('connect', params)

    async def disconnect(self, media: MediaType, source: HubPort, sink: HubPort) -> None:
        """Disonnects each corresponding MediaType of the given source port from the sink port.
        :param media: The sort of media stream to be disconnected
        :param source: Audio source port to be disconnected
        :param sink: Audio sink port to be disconnected
        """
        params: dict[str, Any] = {}
        params['media'] = media
        params['source'] = source
        params['sink'] = sink
        return await self._invoke('disconnect', params)


    class Builder(AbstractBuilder['Mixer']):
        """Creates a Builder for :class:`Mixer`."""

        def __init__(self, media_pipeline: MediaPipeline) -> None:
            super().__init__(Mixer, media_pipeline)
            self._props['mediaPipeline'] = media_pipeline

        async def build(self) -> Mixer:
            return await self._create()

