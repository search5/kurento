# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.media_object import MediaObject

if TYPE_CHECKING:
    from kurento_client.core.gstreamer_dot_details import GstreamerDotDetails


class Hub(MediaObject):
    """A Hub is a routing MediaObject. It connects several endpoints  together"""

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
        """If GST_DEBUG_DUMP_DOT_DIR  environment variable is defined dumps in that directoy a file with the GStreamer dot of the Hub. The element can be queried for certain type of data:

        - SHOW_ALL: default value

        - SHOW_CAPS_DETAILS

        - SHOW_FULL_PARAMS

        - SHOW_MEDIA_TYPE

        - SHOW_NON_DEFAULT_PARAMS

        - SHOW_STATES

        - SHOW_VERBOSE
        :param details: Details of graph
        """
        params: dict[str, Any] = {}
        if details is not None:
            params['details'] = details
        return await self._invoke('dumpGstreamerDot', params)

