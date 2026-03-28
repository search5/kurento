# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from enum import Enum


class VideoCodec(str, Enum):
    """Codec used for transmission of video."""
    H265 = 'H265'
    AV1 = 'AV1'
    VP9 = 'VP9'
    VP8 = 'VP8'
    H264 = 'H264'
    RAW = 'RAW'
