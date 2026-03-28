# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.session_endpoint import SessionEndpoint



class HttpEndpoint(SessionEndpoint):
    """Endpoint that enables Kurento to work as an HTTP server, allowing peer HTTP clients to access media."""

    async def get_url(self) -> str:
        """Obtains the URL associated to this endpoint
        :returns: The url as a String
        """
        return await self._invoke('getUrl')

