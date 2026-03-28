# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.media_event import MediaEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag
    from kurento_client.elements.ice_candidate import IceCandidate


class IceCandidateFoundEvent(MediaEvent):
    """Notifies a new local candidate. These candidates should be sent to the remote peer, to complete the ICE negotiation process.
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param type: Type of event that was raised
    :param candidate: New local candidate
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], type: str, candidate: IceCandidate) -> None:
        super().__init__(source, timestamp_millis, tags, type)
        self.candidate: IceCandidate = candidate
