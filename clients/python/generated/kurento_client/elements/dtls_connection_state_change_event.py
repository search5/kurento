# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.media_event import MediaEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag
    from kurento_client.elements.dtls_connection_state import DtlsConnectionState


class DtlsConnectionStateChangeEvent(MediaEvent):
    """Event fired when and ICE component DTLS connection state changes. See DtlsComponentState for a list of possible states.
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param type: Type of event that was raised
    :param stream_id: The ID of the stream
    :param component_id: The ID of the component
    :param connection_id: ID of the underlying DTLS connection
    :param state: The state of the component
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], type: str, stream_id: str, component_id: str, connection_id: str, state: DtlsConnectionState) -> None:
        super().__init__(source, timestamp_millis, tags, type)
        self.stream_id: str = stream_id
        self.component_id: str = component_id
        self.connection_id: str = connection_id
        self.state: DtlsConnectionState = state
