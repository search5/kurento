# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from enum import Enum


class ServerType(str, Enum):
    """Indicates if the server is a real media server or a proxy"""
    KMS = 'KMS'
    KCS = 'KCS'
