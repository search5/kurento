# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from kurento_client.core.module_info import ModuleInfo
    from kurento_client.core.server_type import ServerType


class ServerInfo:
    """Description of the media server"""

    def __init__(self, version: str, modules: list[ModuleInfo], type: ServerType, capabilities: list[str]) -> None:
        self.version: str = version
        self.modules: list[ModuleInfo] = modules
        self.type: ServerType = type
        self.capabilities: list[str] = capabilities

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['version'] = self.version
        result['modules'] = self.modules
        result['type'] = self.type
        result['capabilities'] = self.capabilities
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ServerInfo:
        return cls(
            version=data.get('version'),
            modules=data.get('modules'),
            type=data.get('type'),
            capabilities=data.get('capabilities')
        )

