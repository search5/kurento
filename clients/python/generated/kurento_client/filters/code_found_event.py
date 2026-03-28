# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.media_event import MediaEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag


class CodeFoundEvent(MediaEvent):
    """Event raised by a ZBarFilter when a code is found in the data being streamed.
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param type: Type of event that was raised
    :param code_type: type of QR code found
    :param value: value contained in the QR code
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], type: str, code_type: str, value: str) -> None:
        super().__init__(source, timestamp_millis, tags, type)
        self.code_type: str = code_type
        self.value: str = value
