# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional



class CodecConfiguration:
    """Defines specific configuration for codecs"""

    def __init__(self, name: Optional[str] = None, properties: Optional[dict[str, str]] = None) -> None:
        self.name: Optional[str] = name
        self.properties: Optional[dict[str, str]] = properties

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        if self.name is not None:
            result['name'] = self.name
        if self.properties is not None:
            result['properties'] = self.properties
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> CodecConfiguration:
        return cls(
            name=data.get('name'),
            properties=data.get('properties')
        )

