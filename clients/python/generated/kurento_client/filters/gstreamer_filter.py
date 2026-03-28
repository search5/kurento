# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.filter import Filter
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.core.media_pipeline import MediaPipeline
    from kurento_client.core.filter_type import FilterType


class GStreamerFilter(Filter):
    """A generic filter that allows injecting a single GStreamer element. The current implementation of GStreamerFilter only allows single elements to be injected; one cannot indicate more than one at the same time; use several GStreamerFilters if you need to inject more than one element into the pipeline. Note that usage of some popular GStreamer elements requires installation of additional packages. For example, overlay elements such as *timeoverlay* or *textoverlay* require installation of the **gstreamer1.0-x** package, which will also install the *Pango* rendering library."""

    async def get_command(self) -> str:
        """Get String used to instantiate the GStreamer element, as in gst-launch (https://gstreamer.freedesktop.org/documentation/tools/gst-launch.html)."""
        return await self._invoke('getCommand')

    async def set_element_property(self, property_name: str, property_value: str) -> None:
        """Provide a value to one of the GStreamer element's properties.
        :param property_name: Name of the property that needs to be modified in the GStreamer element.
        :param property_value: Value that must be assigned to the property.
        """
        params: dict[str, Any] = {}
        params['propertyName'] = property_name
        params['propertyValue'] = property_value
        return await self._invoke('setElementProperty', params)


    class Builder(AbstractBuilder['GStreamerFilter']):
        """Creates a Builder for :class:`GStreamerFilter`."""

        def __init__(self, media_pipeline: MediaPipeline, command: str) -> None:
            super().__init__(GStreamerFilter, media_pipeline)
            self._props['mediaPipeline'] = media_pipeline
            self._props['command'] = command

        def with_filter_type(self, filter_type: FilterType) -> GStreamerFilter.Builder:
            """Sets a value for ``filterType`` in Builder for :class:`GStreamerFilter`."""
            self._props['filterType'] = filter_type
            return self

        async def build(self) -> GStreamerFilter:
            return await self._create()

