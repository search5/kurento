# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.media_event import MediaEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag
    from kurento_client.core.media_flow_state import MediaFlowState
    from kurento_client.core.media_type import MediaType


class MediaFlowInStateChangedEvent(MediaEvent):
    """Fired when the incoming media flow begins or ends. The event contains:

    - State: whether the endpoint is receiving media (FLOWING) or not (NOT_FLOWING).

    - padName. The name of the pad that changed state.

    - MediaType: The type of media flowing.
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param type: Type of event that was raised
    :param state: Current media state
    :param pad_name: Name of the pad which has media
    :param media_type: Type of media that is flowing
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], type: str, state: MediaFlowState, pad_name: str, media_type: MediaType) -> None:
        super().__init__(source, timestamp_millis, tags, type)
        self.state: MediaFlowState = state
        self.pad_name: str = pad_name
        self.media_type: MediaType = media_type
