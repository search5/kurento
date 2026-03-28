# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.filter import Filter
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.core.media_pipeline import MediaPipeline


class FaceOverlayFilter(Filter):
    """FaceOverlayFilter interface. This type of Filter detects faces in a video feed. The face is then overlaid with an image."""

    async def unset_overlayed_image(self) -> None:
        """Clear the image to be shown over each detected face. Stops overlaying the faces."""
        return await self._invoke('unsetOverlayedImage')

    async def set_overlayed_image(self, uri: str, offset_xpercent: float, offset_ypercent: float, width_percent: float, height_percent: float) -> None:
        """Sets the image to use as overlay on the detected faces.
        :param uri: URI where the image is located
        :param offset_xpercent: the offset applied to the image, from the X coordinate of the detected face upper right corner. A positive value indicates right displacement, while a negative value moves the overlaid image to the left. This offset is specified as a percentage of the face width. For example, to cover the detected face with the overlaid image, the parameter has to be ``0.0``. Values of ``1.0`` or ``-1.0`` indicate that the image upper right corner will be at the face´s X coord, +- the face´s width. **Note** The parameter name is misleading, the value is not a percent but a ratio
        :param offset_ypercent: the offset applied to the image, from the Y coordinate of the detected face upper right corner. A positive value indicates up displacement, while a negative value moves the overlaid image down. This offset is specified as a percentage of the face width. For example, to cover the detected face with the overlaid image, the parameter has to be ``0.0``. Values of ``1.0`` or ``-1.0`` indicate that the image upper right corner will be at the face´s Y coord, +- the face´s width. **Note** The parameter name is misleading, the value is not a percent but a ratio
        :param width_percent: proportional width of the overlaid image, relative to the width of the detected face. A value of 1.0 implies that the overlaid image will have the same width as the detected face. Values greater than 1.0 are allowed, while negative values are forbidden. **Note** The parameter name is misleading, the value is not a percent but a ratio
        :param height_percent: proportional height of the overlaid image, relative to the height of the detected face. A value of 1.0 implies that the overlaid image will have the same height as the detected face. Values greater than 1.0 are allowed, while negative values are forbidden. **Note** The parameter name is misleading, the value is not a percent but a ratio
        """
        params: dict[str, Any] = {}
        params['uri'] = uri
        params['offsetXPercent'] = offset_xpercent
        params['offsetYPercent'] = offset_ypercent
        params['widthPercent'] = width_percent
        params['heightPercent'] = height_percent
        return await self._invoke('setOverlayedImage', params)


    class Builder(AbstractBuilder['FaceOverlayFilter']):
        """Creates a Builder for :class:`FaceOverlayFilter`."""

        def __init__(self, media_pipeline: MediaPipeline) -> None:
            super().__init__(FaceOverlayFilter, media_pipeline)
            self._props['mediaPipeline'] = media_pipeline

        async def build(self) -> FaceOverlayFilter:
            return await self._create()

