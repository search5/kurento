# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from enum import Enum


class DtlsConnectionState(str, Enum):
    """States of a DTLS connection."""
    NEW = 'NEW'
    CLOSED = 'CLOSED'
    FAILED = 'FAILED'
    CONNECTING = 'CONNECTING'
    CONNECTED = 'CONNECTED'
