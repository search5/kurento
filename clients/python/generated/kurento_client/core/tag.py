# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional



class Tag:
    """Pair key-value with info about a MediaObject"""

    def __init__(self, key: str, value: str) -> None:
        self.key: str = key
        self.value: str = value

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['key'] = self.key
        result['value'] = self.value
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Tag:
        return cls(
            key=data.get('key'),
            value=data.get('value')
        )

