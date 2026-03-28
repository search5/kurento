# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.media_element import MediaElement
from kurento_client.base import AbstractBuilder

if TYPE_CHECKING:
    from kurento_client.core.hub import Hub


class HubPort(MediaElement):
    """This MediaElement specifies a connection with a Hub"""


    class Builder(AbstractBuilder['HubPort']):
        """Creates a Builder for :class:`HubPort`."""

        def __init__(self, hub: Hub) -> None:
            super().__init__(HubPort, hub)
            self._props['hub'] = hub

        async def build(self) -> HubPort:
            return await self._create()

