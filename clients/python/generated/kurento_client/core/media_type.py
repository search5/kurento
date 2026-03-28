# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from enum import Enum


class MediaType(str, Enum):
    """Type of media stream to be exchanged. Can take the values AUDIO, DATA or VIDEO."""
    AUDIO = 'AUDIO'
    DATA = 'DATA'
    VIDEO = 'VIDEO'
