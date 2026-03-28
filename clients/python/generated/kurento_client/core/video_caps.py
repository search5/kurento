# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from kurento_client.core.video_codec import VideoCodec
    from kurento_client.core.fraction import Fraction


class VideoCaps:
    """Format for video media"""

    def __init__(self, codec: VideoCodec, framerate: Fraction) -> None:
        self.codec: VideoCodec = codec
        self.framerate: Fraction = framerate

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['codec'] = self.codec
        result['framerate'] = self.framerate
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> VideoCaps:
        return cls(
            codec=data.get('codec'),
            framerate=data.get('framerate')
        )

