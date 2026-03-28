# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from enum import Enum


class RTCDataChannelState(str, Enum):
    """Represents the state of the RTCDataChannel"""
    connecting = 'connecting'
    open = 'open'
    closing = 'closing'
    closed = 'closed'
