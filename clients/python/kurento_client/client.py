"""Kurento Client — entry point for connecting to Kurento Media Server."""

from __future__ import annotations

import logging
from typing import Any, Callable

from kurento_jsonrpc import JsonRpcClient
from kurento_client.base import KurentoObject

logger = logging.getLogger(__name__)


class KurentoClient:
    """Async client for Kurento Media Server.

    Usage::

        client = await KurentoClient.create("ws://localhost:8888/kurento")
        pipeline = await client.create_media_pipeline()
        # ... use pipeline ...
        await pipeline.release()
        await client.close()
    """

    def __init__(self, rpc: JsonRpcClient) -> None:
        self._rpc = rpc
        self._objects: dict[str, KurentoObject] = {}
        self._listeners: dict[str, Callable[..., Any]] = {}  # subscription_id → listener
        self._sub_to_object: dict[str, str] = {}  # subscription_id → object_ref
        self._rpc.set_notification_handler(self._on_notification)

    @classmethod
    async def create(cls, url: str) -> KurentoClient:
        """Connect to a Kurento Media Server and return a client instance.

        :param url: WebSocket URL, e.g. ``ws://localhost:8888/kurento``
        :returns: Connected KurentoClient
        """
        rpc = JsonRpcClient(url)
        await rpc.connect()
        return cls(rpc)

    async def close(self) -> None:
        """Close the connection to the server."""
        await self._rpc.close()
        self._objects.clear()
        self._listeners.clear()
        self._sub_to_object.clear()

    @property
    def is_closed(self) -> bool:
        return self._rpc.is_closed

    # ------------------------------------------------------------------
    # Object creation
    # ------------------------------------------------------------------

    async def create_media_pipeline(self, **kwargs: Any) -> Any:
        """Create a new MediaPipeline on the server.

        :returns: A MediaPipeline instance.
        """
        return await self._create_object("MediaPipeline", {}, **kwargs)

    async def _create_object(
        self,
        remote_type: str,
        constructor_params: dict[str, Any],
        **kwargs: Any,
    ) -> KurentoObject:
        """Low-level: create any remote object."""
        from kurento_client.base import _flatten

        params: dict[str, Any] = {
            "type": remote_type,
            "constructorParams": {k: _flatten(v) for k, v in constructor_params.items()},
        }
        if kwargs:
            params["properties"] = {k: _flatten(v) for k, v in kwargs.items()}

        result = await self._rpc.request("create", params)
        object_ref = str(result)

        obj = KurentoObject(self, object_ref, remote_type)
        self._register_object(object_ref, obj)
        return obj

    # ------------------------------------------------------------------
    # Object registry
    # ------------------------------------------------------------------

    def _register_object(self, object_ref: str, obj: KurentoObject) -> None:
        self._objects[object_ref] = obj

    def _unregister_object(self, object_ref: str) -> None:
        self._objects.pop(object_ref, None)
        # Also remove listeners for this object
        to_remove = [
            sub_id for sub_id, obj_ref in self._sub_to_object.items()
            if obj_ref == object_ref
        ]
        for sub_id in to_remove:
            self._listeners.pop(sub_id, None)
            self._sub_to_object.pop(sub_id, None)

    # ------------------------------------------------------------------
    # Event listeners
    # ------------------------------------------------------------------

    def _register_listener(
        self, object_ref: str, subscription_id: str, listener: Callable[..., Any]
    ) -> None:
        self._listeners[subscription_id] = listener
        self._sub_to_object[subscription_id] = object_ref

    def _unregister_listener(self, subscription_id: str) -> None:
        self._listeners.pop(subscription_id, None)
        self._sub_to_object.pop(subscription_id, None)

    def _on_notification(self, method: str, params: dict[str, Any]) -> None:
        """Handle server-initiated notifications."""
        if method == "onEvent":
            self._dispatch_event(params.get("value", {}))
        else:
            logger.debug("Unknown notification: %s", method)

    def _dispatch_event(self, value: dict[str, Any]) -> None:
        """Dispatch an event notification to the registered listener."""
        subscription_id = str(value.get("subscription", ""))
        event_type = value.get("type", "")
        data = value.get("data", {})

        listener = self._listeners.get(subscription_id)
        if listener is None:
            logger.debug(
                "No listener for subscription %s (event %s)", subscription_id, event_type
            )
            return

        try:
            result = listener(data)
            # Support both sync and async listeners
            if hasattr(result, '__await__'):
                import asyncio
                asyncio.ensure_future(result)
        except Exception:
            logger.exception("Error in event listener for %s", event_type)

    def __repr__(self) -> str:
        state = "closed" if self.is_closed else "connected"
        return f"<KurentoClient {state} objects={len(self._objects)}>"
