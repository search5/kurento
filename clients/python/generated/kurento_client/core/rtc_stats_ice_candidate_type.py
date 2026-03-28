# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from enum import Enum


class RTCStatsIceCandidateType(str, Enum):
    """Types of candidates"""
    host = 'host'
    serverreflexive = 'serverreflexive'
    peerreflexive = 'peerreflexive'
    relayed = 'relayed'
