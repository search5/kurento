# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from enum import Enum


class AudioCodec(str, Enum):
    """Codec used for transmission of audio."""
    OPUS = 'OPUS'
    PCMU = 'PCMU'
    PCMA = 'PCMA'
    RAW = 'RAW'
