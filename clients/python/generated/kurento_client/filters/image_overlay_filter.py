# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.filter import Filter
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.core.media_pipeline import MediaPipeline


class ImageOverlayFilter(Filter):
    """ImageOverlayFilter interface. This type of Filter draws an image in a configured position over a video feed."""

    async def remove_image(self, id: str) -> None:
        """Remove the image with the given ID.
        :param id: Image ID to be removed
        """
        params: dict[str, Any] = {}
        params['id'] = id
        return await self._invoke('removeImage', params)

    async def add_image(self, id: str, uri: str, offset_xpercent: float, offset_ypercent: float, width_percent: float, height_percent: float, keep_aspect_ratio: bool, center: bool) -> None:
        """Add an image to be used as overlay.
        :param id: image ID
        :param uri: URI where the image is located
        :param offset_xpercent: Percentage relative to the image width to calculate the X coordinate of the position (left upper corner) [0..1]
        :param offset_ypercent: Percentage relative to the image height to calculate the Y coordinate of the position (left upper corner) [0..1]
        :param width_percent: Proportional width of the overlaid image, relative to the width of the video [0..1].
        :param height_percent: Proportional height of the overlaid image, relative to the height of the video [0..1].
        :param keep_aspect_ratio: Keep the aspect ratio of the original image.
        :param center: If the image doesn't fit in the dimensions, the image will be center into the region defined by height and width.
        """
        params: dict[str, Any] = {}
        params['id'] = id
        params['uri'] = uri
        params['offsetXPercent'] = offset_xpercent
        params['offsetYPercent'] = offset_ypercent
        params['widthPercent'] = width_percent
        params['heightPercent'] = height_percent
        params['keepAspectRatio'] = keep_aspect_ratio
        params['center'] = center
        return await self._invoke('addImage', params)


    class Builder(AbstractBuilder['ImageOverlayFilter']):
        """Creates a Builder for :class:`ImageOverlayFilter`."""

        def __init__(self, media_pipeline: MediaPipeline) -> None:
            super().__init__(ImageOverlayFilter, media_pipeline)
            self._props['mediaPipeline'] = media_pipeline

        async def build(self) -> ImageOverlayFilter:
            return await self._create()

