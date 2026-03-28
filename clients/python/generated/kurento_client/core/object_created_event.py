# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.raise_base_event import RaiseBaseEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag


class ObjectCreatedEvent(RaiseBaseEvent):
    """Indicates that an object has been created on the media server
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param object: The object that has been created
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], object: MediaObject) -> None:
        super().__init__(source, timestamp_millis, tags)
        self.object: MediaObject = object
