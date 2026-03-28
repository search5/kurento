# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from kurento_client.core.audio_codec import AudioCodec


class AudioCaps:
    """Format for audio media"""

    def __init__(self, codec: AudioCodec, bitrate: int) -> None:
        self.codec: AudioCodec = codec
        self.bitrate: int = bitrate

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['codec'] = self.codec
        result['bitrate'] = self.bitrate
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> AudioCaps:
        return cls(
            codec=data.get('codec'),
            bitrate=data.get('bitrate')
        )

