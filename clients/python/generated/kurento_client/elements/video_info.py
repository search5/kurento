# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional



class VideoInfo:

    def __init__(self, is_seekable: bool, seekable_init: int, seekable_end: int, duration: int) -> None:
        self.is_seekable: bool = is_seekable
        self.seekable_init: int = seekable_init
        self.seekable_end: int = seekable_end
        self.duration: int = duration

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['isSeekable'] = self.is_seekable
        result['seekableInit'] = self.seekable_init
        result['seekableEnd'] = self.seekable_end
        result['duration'] = self.duration
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> VideoInfo:
        return cls(
            is_seekable=data.get('isSeekable'),
            seekable_init=data.get('seekableInit'),
            seekable_end=data.get('seekableEnd'),
            duration=data.get('duration')
        )

