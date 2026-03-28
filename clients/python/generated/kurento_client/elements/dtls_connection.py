# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from kurento_client.elements.dtls_connection_state import DtlsConnectionState


class DtlsConnection:
    """The DTLS connection state for a certain stream and component."""

    def __init__(self, stream_id: str, component_id: str, connection_id: str, state: DtlsConnectionState) -> None:
        self.stream_id: str = stream_id
        self.component_id: str = component_id
        self.connection_id: str = connection_id
        self.state: DtlsConnectionState = state

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['streamId'] = self.stream_id
        result['componentId'] = self.component_id
        result['connectionId'] = self.connection_id
        result['state'] = self.state
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> DtlsConnection:
        return cls(
            stream_id=data.get('streamId'),
            component_id=data.get('componentId'),
            connection_id=data.get('connectionId'),
            state=data.get('state')
        )

