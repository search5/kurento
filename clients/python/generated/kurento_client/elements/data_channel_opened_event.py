# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.media_event import MediaEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag


class DataChannelOpenedEvent(MediaEvent):
    """Event fired when a new data channel is created.
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param type: Type of event that was raised
    :param channel_id: The channel identifier
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], type: str, channel_id: int) -> None:
        super().__init__(source, timestamp_millis, tags, type)
        self.channel_id: int = channel_id
