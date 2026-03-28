# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from kurento_client.elements.ice_component_state import IceComponentState


class IceConnection:
    """The ICE connection state for a certain stream and component."""

    def __init__(self, stream_id: str, component_id: int, state: IceComponentState) -> None:
        self.stream_id: str = stream_id
        self.component_id: int = component_id
        self.state: IceComponentState = state

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['streamId'] = self.stream_id
        result['componentId'] = self.component_id
        result['state'] = self.state
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> IceConnection:
        return cls(
            stream_id=data.get('streamId'),
            component_id=data.get('componentId'),
            state=data.get('state')
        )

