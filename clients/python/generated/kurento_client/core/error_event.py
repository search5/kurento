# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.raise_base_event import RaiseBaseEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag


class ErrorEvent(RaiseBaseEvent):
    """Fired whenever an undefined error related to the MediaObject has occurred
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param description: Textual description of the error
    :param error_code: Server side integer error code
    :param type: Integer code as a String
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], description: str, error_code: int, type: str) -> None:
        super().__init__(source, timestamp_millis, tags)
        self.description: str = description
        self.error_code: int = error_code
        self.type: str = type
