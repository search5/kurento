# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from kurento_client.core.media_event import MediaEvent
if TYPE_CHECKING:
    from kurento_client.core.media_object import MediaObject
    from kurento_client.core.tag import Tag
    from kurento_client.core.media_transcoding_state import MediaTranscodingState
    from kurento_client.core.media_type import MediaType


class MediaTranscodingStateChangedEvent(MediaEvent):
    """Event fired when an incoming media begins and codec transcoding is either required or not.
    :param source: Object that raised the event
    :param timestamp_millis: The timestamp associated with this event: Milliseconds elapsed since the UNIX Epoch (Jan 1, 1970, UTC).
    :param tags: 
    :param type: Type of event that was raised
    :param state: Current transcoding state; either enabled or disabled.
    :param bin_name: Name of the GStreamer bin which is processing the media.
    :param media_type: Type of media that is being processed; either audio or video.
    """

    def __init__(self, source: MediaObject, timestamp_millis: str, tags: list[Tag], type: str, state: MediaTranscodingState, bin_name: str, media_type: MediaType) -> None:
        super().__init__(source, timestamp_millis, tags, type)
        self.state: MediaTranscodingState = state
        self.bin_name: str = bin_name
        self.media_type: MediaType = media_type
