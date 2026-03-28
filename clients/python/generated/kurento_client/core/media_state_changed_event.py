# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.media_event import MediaEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag
    from kurento_client.core.media_state import MediaState


class MediaStateChangedEvent(MediaEvent):
    """This event is fired when the media connection between two peers changes, based on the RTCP packet flow. It contains the old and the new state. Possible values are

    - CONNECTED

    - DISCONNECTED
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param type: Type of event that was raised
    :param old_state: The previous state
    :param new_state: The new state
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], type: str, old_state: MediaState, new_state: MediaState) -> None:
        super().__init__(source, timestamp_millis, tags, type)
        self.old_state: MediaState = old_state
        self.new_state: MediaState = new_state
