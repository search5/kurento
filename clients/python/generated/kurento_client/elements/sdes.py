# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from kurento_client.elements.crypto_suite import CryptoSuite


class SDES:
    """Security Descriptions for Media Streams"""

    def __init__(self, key: Optional[str] = None, key_base64: Optional[str] = None, crypto: Optional[CryptoSuite] = None) -> None:
        self.key: Optional[str] = key
        self.key_base64: Optional[str] = key_base64
        self.crypto: Optional[CryptoSuite] = crypto

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        if self.key is not None:
            result['key'] = self.key
        if self.key_base64 is not None:
            result['keyBase64'] = self.key_base64
        if self.crypto is not None:
            result['crypto'] = self.crypto
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> SDES:
        return cls(
            key=data.get('key'),
            key_base64=data.get('keyBase64'),
            crypto=data.get('crypto')
        )

