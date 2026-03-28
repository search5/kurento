# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.media_event import MediaEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag
    from kurento_client.elements.ice_candidate_pair import IceCandidatePair


class NewCandidatePairSelectedEvent(MediaEvent):
    """Event fired when a new pair of ICE candidates is used by the ICE library. This could also happen in the middle of a session, though not likely.
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param type: Type of event that was raised
    :param candidate_pair: The new pair of candidates
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], type: str, candidate_pair: IceCandidatePair) -> None:
        super().__init__(source, timestamp_millis, tags, type)
        self.candidate_pair: IceCandidatePair = candidate_pair
