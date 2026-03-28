# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

if TYPE_CHECKING:
    from kurento_client.core.media_element import MediaElement
    from kurento_client.core.media_type import MediaType


class ElementConnectionData:

    def __init__(self, source: MediaElement, sink: MediaElement, type: MediaType, source_description: str, sink_description: str) -> None:
        self.source: MediaElement = source
        self.sink: MediaElement = sink
        self.type: MediaType = type
        self.source_description: str = source_description
        self.sink_description: str = sink_description

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
        result['source'] = self.source
        result['sink'] = self.sink
        result['type'] = self.type
        result['sourceDescription'] = self.source_description
        result['sinkDescription'] = self.sink_description
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ElementConnectionData:
        return cls(
            source=data.get('source'),
            sink=data.get('sink'),
            type=data.get('type'),
            source_description=data.get('sourceDescription'),
            sink_description=data.get('sinkDescription')
        )

