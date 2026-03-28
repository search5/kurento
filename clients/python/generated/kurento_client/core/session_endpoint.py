# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.endpoint import Endpoint

if TYPE_CHECKING:
    from kurento_client.core.media_session_terminated_event import MediaSessionTerminatedEvent
    from kurento_client.core.media_session_started_event import MediaSessionStartedEvent


class SessionEndpoint(Endpoint):
    """All networked Endpoints that require to manage connection sessions with remote peers implement this interface."""

    async def add_media_session_terminated_listener(
        self,
        listener: Callable[[MediaSessionTerminatedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`MediaSessionTerminatedEvent`.

        :param listener: Callable invoked on each :class:`MediaSessionTerminatedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('MediaSessionTerminated', listener)

    async def remove_media_session_terminated_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`MediaSessionTerminatedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_media_session_terminated_listener`.
        """
        await self._unsubscribe(subscription_id)

    async def add_media_session_started_listener(
        self,
        listener: Callable[[MediaSessionStartedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`MediaSessionStartedEvent`.

        :param listener: Callable invoked on each :class:`MediaSessionStartedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('MediaSessionStarted', listener)

    async def remove_media_session_started_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`MediaSessionStartedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_media_session_started_listener`.
        """
        await self._unsubscribe(subscription_id)

