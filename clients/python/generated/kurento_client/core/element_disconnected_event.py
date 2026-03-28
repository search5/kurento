# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.media_event import MediaEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag
    from kurento_client.core.media_element import MediaElement
    from kurento_client.core.media_type import MediaType


class ElementDisconnectedEvent(MediaEvent):
    """Indicates that an element has been disconnected from another
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param type: Type of event that was raised
    :param sink: sink element in previous connection
    :param media_type: Media type of the previous connection
    :param source_media_description: Description of the source media
    :param sink_media_description: Description of the sink media
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], type: str, sink: MediaElement, media_type: MediaType, source_media_description: str, sink_media_description: str) -> None:
        super().__init__(source, timestamp_millis, tags, type)
        self.sink: MediaElement = sink
        self.media_type: MediaType = media_type
        self.source_media_description: str = source_media_description
        self.sink_media_description: str = sink_media_description
