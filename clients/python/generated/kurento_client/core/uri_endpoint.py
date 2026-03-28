# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.endpoint import Endpoint

if TYPE_CHECKING:
    from kurento_client.core.uri_endpoint_state import UriEndpointState
    from kurento_client.core.uri_endpoint_state_changed_event import UriEndpointStateChangedEvent


class UriEndpoint(Endpoint):
    """Interface for endpoints the require a URI to work. An example of this, would be a PlayerEndpoint whose URI property could be used to locate a file to stream."""

    async def get_uri(self) -> str:
        """Get The uri for this endpoint."""
        return await self._invoke('getUri')

    async def get_state(self) -> UriEndpointState:
        """Get State of the endpoint"""
        return await self._invoke('getState')

    async def pause(self) -> None:
        """Pauses the feed"""
        return await self._invoke('pause')

    async def stop(self) -> None:
        """Stops the feed"""
        return await self._invoke('stop')

    async def add_uri_endpoint_state_changed_listener(
        self,
        listener: Callable[[UriEndpointStateChangedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`UriEndpointStateChangedEvent`.

        :param listener: Callable invoked on each :class:`UriEndpointStateChangedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('UriEndpointStateChanged', listener)

    async def remove_uri_endpoint_state_changed_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`UriEndpointStateChangedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_uri_endpoint_state_changed_listener`.
        """
        await self._unsubscribe(subscription_id)

