# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from enum import Enum


class StatsType(str, Enum):
    """The type of the object."""
    inboundrtp = 'inboundrtp'
    outboundrtp = 'outboundrtp'
    session = 'session'
    datachannel = 'datachannel'
    track = 'track'
    transport = 'transport'
    candidatepair = 'candidatepair'
    localcandidate = 'localcandidate'
    remotecandidate = 'remotecandidate'
    element = 'element'
    endpoint = 'endpoint'
