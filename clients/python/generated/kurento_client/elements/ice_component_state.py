# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from enum import Enum


class IceComponentState(str, Enum):
    """States of an ICE component."""
    DISCONNECTED = 'DISCONNECTED'
    GATHERING = 'GATHERING'
    CONNECTING = 'CONNECTING'
    CONNECTED = 'CONNECTED'
    READY = 'READY'
    FAILED = 'FAILED'
