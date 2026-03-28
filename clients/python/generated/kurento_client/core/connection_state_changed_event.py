# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.media_event import MediaEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag
    from kurento_client.core.connection_state import ConnectionState


class ConnectionStateChangedEvent(MediaEvent):
    """This event is raised when the connection between two peers changes. It contains the old and the new state. Possible values are

    - CONNECTED

    - DISCONNECTED
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param type: Type of event that was raised
    :param old_state: The previous state
    :param new_state: The new state
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], type: str, old_state: ConnectionState, new_state: ConnectionState) -> None:
        super().__init__(source, timestamp_millis, tags, type)
        self.old_state: ConnectionState = old_state
        self.new_state: ConnectionState = new_state
