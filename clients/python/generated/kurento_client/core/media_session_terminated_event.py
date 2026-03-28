# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.media_event import MediaEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag


class MediaSessionTerminatedEvent(MediaEvent):
    """Event raised when the endpoint has finished its operation and the connection has been tore down. This event contains no data, and will be raised in these scenarios:

    - An *HttpEndpoint* has finished serving on its URL, or the URL expired.
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param type: Type of event that was raised
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], type: str) -> None:
        super().__init__(source, timestamp_millis, tags, type)
