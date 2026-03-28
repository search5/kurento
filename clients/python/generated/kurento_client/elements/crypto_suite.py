# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

from enum import Enum


class CryptoSuite(str, Enum):
    """Describes the encryption and authentication algorithms"""
    AES_128_CM_HMAC_SHA1_32 = 'AES_128_CM_HMAC_SHA1_32'
    AES_128_CM_HMAC_SHA1_80 = 'AES_128_CM_HMAC_SHA1_80'
    AES_256_CM_HMAC_SHA1_32 = 'AES_256_CM_HMAC_SHA1_32'
    AES_256_CM_HMAC_SHA1_80 = 'AES_256_CM_HMAC_SHA1_80'
