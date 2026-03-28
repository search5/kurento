# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.media_event import MediaEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag
    from kurento_client.elements.ice_component_state import IceComponentState


class IceComponentStateChangedEvent(MediaEvent):
    """Event fired when and ICE component state changes. See IceComponentState for a list of possible states.
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param type: Type of event that was raised
    :param stream_id: The ID of the stream
    :param component_id: The ID of the component
    :param state: The state of the component
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], type: str, stream_id: int, component_id: int, state: IceComponentState) -> None:
        super().__init__(source, timestamp_millis, tags, type)
        self.stream_id: int = stream_id
        self.component_id: int = component_id
        self.state: IceComponentState = state
