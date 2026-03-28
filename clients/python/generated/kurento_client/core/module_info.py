# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional



class ModuleInfo:
    """Description of a loaded modules"""

    def __init__(self, version: str, name: str, generation_time: str, factories: list[str]) -> None:
        self.version: str = version
        self.name: str = name
        self.generation_time: str = generation_time
        self.factories: list[str] = factories

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['version'] = self.version
        result['name'] = self.name
        result['generationTime'] = self.generation_time
        result['factories'] = self.factories
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ModuleInfo:
        return cls(
            version=data.get('version'),
            name=data.get('name'),
            generation_time=data.get('generationTime'),
            factories=data.get('factories')
        )

