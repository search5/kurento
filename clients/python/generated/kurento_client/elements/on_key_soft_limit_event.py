# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.media_event import MediaEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag
    from kurento_client.core.media_type import MediaType


class OnKeySoftLimitEvent(MediaEvent):
    """Fired when encryption is used and any stream reached the soft key usage limit, which means it will expire soon.
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param type: Type of event that was raised
    :param media_type: The media stream
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], type: str, media_type: MediaType) -> None:
        super().__init__(source, timestamp_millis, tags, type)
        self.media_type: MediaType = media_type
