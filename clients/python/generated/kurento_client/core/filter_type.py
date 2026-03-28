# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from enum import Enum


class FilterType(str, Enum):
    """Type of filter to be created. Can take the values AUDIO, VIDEO or AUTODETECT."""
    AUDIO = 'AUDIO'
    AUTODETECT = 'AUTODETECT'
    VIDEO = 'VIDEO'
