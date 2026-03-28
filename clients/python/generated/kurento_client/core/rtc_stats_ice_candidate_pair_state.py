# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from enum import Enum


class RTCStatsIceCandidatePairState(str, Enum):
    """Represents the state of the checklist for the local and remote candidates in a pair."""
    frozen = 'frozen'
    waiting = 'waiting'
    inprogress = 'inprogress'
    failed = 'failed'
    succeeded = 'succeeded'
    cancelled = 'cancelled'
