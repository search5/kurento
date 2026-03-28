# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.hub import Hub
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.core.hub_port import HubPort
    from kurento_client.core.media_pipeline import MediaPipeline


class AlphaBlending(Hub):
    """A Hub that mixes the MediaType#AUDIO stream of its connected sources and constructs one output with MediaType#VIDEO streams of its connected sources into its sink"""

    async def set_master(self, source: HubPort, z_order: int) -> None:
        """Sets the source port that will be the master entry to the mixer
        :param source: The reference to the HubPort setting as master port
        :param z_order: The order in z to draw the master image
        """
        params: dict[str, Any] = {}
        params['source'] = source
        params['zOrder'] = z_order
        return await self._invoke('setMaster', params)

    async def set_port_properties(self, relative_x: float, relative_y: float, z_order: int, relative_width: float, relative_height: float, port: HubPort) -> None:
        """Configure the blending mode of one port.
        :param relative_x: The x position relative to the master port. Values from 0 to 1 are accepted. The value 0, indicates the coordinate 0 in the master image.
        :param relative_y: The y position relative to the master port. Values from 0 to 1 are accepted. The value 0, indicates the coordinate 0 in the master image.
        :param z_order: The order in z to draw the images. The greatest value of z is in the top.
        :param relative_width: The image width relative to the master port width. Values from 0 to 1 are accepted.
        :param relative_height: The image height relative to the master port height. Values from 0 to 1 are accepted.
        :param port: The reference to the confingured port.
        """
        params: dict[str, Any] = {}
        params['relativeX'] = relative_x
        params['relativeY'] = relative_y
        params['zOrder'] = z_order
        params['relativeWidth'] = relative_width
        params['relativeHeight'] = relative_height
        params['port'] = port
        return await self._invoke('setPortProperties', params)


    class Builder(AbstractBuilder['AlphaBlending']):
        """Creates a Builder for :class:`AlphaBlending`."""

        def __init__(self, media_pipeline: MediaPipeline) -> None:
            super().__init__(AlphaBlending, media_pipeline)
            self._props['mediaPipeline'] = media_pipeline

        async def build(self) -> AlphaBlending:
            return await self._create()

