# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.media_object import MediaObject

if TYPE_CHECKING:
    from kurento_client.core.gstreamer_dot_details import GstreamerDotDetails


class MediaPipeline(MediaObject):
    """A pipeline is a container for a collection of MediaElements. It offers the methods needed to control the creation and connection of elements inside a certain pipeline."""

    async def get_latency_stats(self) -> bool:
        """Get If statistics about pipeline latency are enabled for all mediaElements"""
        return await self._invoke('getLatencyStats')

    async def set_latency_stats(self, latency_stats: bool) -> None:
        """Set If statistics about pipeline latency are enabled for all mediaElements"""
        await self._invoke('setLatencyStats', {'latencyStats': latency_stats})

    async def get_gstreamer_dot(self, details: Optional[GstreamerDotDetails] = None) -> str:
        """Returns a string in dot (graphviz) format that represents the gstreamer elements inside the pipeline
        :param details: Details of graph
        :returns: The dot graph.
        """
        params: dict[str, Any] = {}
        if details is not None:
            params['details'] = details
        return await self._invoke('getGstreamerDot', params)

    async def dump_gstreamer_dot(self, details: Optional[GstreamerDotDetails] = None) -> None:
        """If GST_DEBUG_DUMP_DOT_DIR  environment variable is defined dumps in that directoy a file with the GStreamer dot of the pipeline
        :param details: Details of graph
        """
        params: dict[str, Any] = {}
        if details is not None:
            params['details'] = details
        return await self._invoke('dumpGstreamerDot', params)

