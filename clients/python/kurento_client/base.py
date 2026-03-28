"""Base classes for Kurento Python Client."""

from __future__ import annotations

import logging
from typing import TYPE_CHECKING, Any, Callable, Generic, TypeVar, Union

if TYPE_CHECKING:
    from kurento_client.client import KurentoClient

logger = logging.getLogger(__name__)

T = TypeVar('T')


class KurentoObject:
    """Base class for all Kurento remote objects.

    Every generated remote class (MediaPipeline, WebRtcEndpoint, etc.)
    inherits from this. It holds a reference to the KurentoClient and
    the server-side object ID, and provides invoke/subscribe/release.
    """

    def __init__(
        self,
        client: KurentoClient,
        object_ref: str,
        remote_type: str,
    ) -> None:
        self._client = client
        self._object_ref = object_ref
        self._remote_type = remote_type

    @property
    def id(self) -> str:
        """Server-assigned object identifier."""
        return self._object_ref

    async def _invoke(self, method: str, params: dict[str, Any] | None = None) -> Any:
        """Invoke a method on this remote object."""
        operation_params = {}
        if params:
            for key, value in params.items():
                operation_params[key] = _flatten(value)

        result = await self._client._rpc.request("invoke", {
            "object": self._object_ref,
            "operation": method,
            "operationParams": operation_params,
        })
        return _unflatten(result)

    async def _subscribe(self, event_type: str, listener: Callable[..., Any]) -> str:
        """Subscribe to an event on this remote object."""
        result = await self._client._rpc.request("subscribe", {
            "object": self._object_ref,
            "type": event_type,
        })
        subscription_id = str(result)
        self._client._register_listener(self._object_ref, subscription_id, listener)
        return subscription_id

    async def _unsubscribe(self, subscription_id: str) -> None:
        """Unsubscribe from an event."""
        await self._client._rpc.request("unsubscribe", {
            "object": self._object_ref,
            "subscription": subscription_id,
        })
        self._client._unregister_listener(subscription_id)

    async def release(self) -> None:
        """Release this remote object on the server."""
        await self._client._rpc.request("release", {
            "object": self._object_ref,
        })
        self._client._unregister_object(self._object_ref)

    def __repr__(self) -> str:
        return f"<{self._remote_type} {self._object_ref}>"


class AbstractBuilder(Generic[T]):
    """Base class for the Builder pattern used by non-abstract remote classes."""

    def __init__(self, target_class: type[T], *args: Any) -> None:
        self._target_class = target_class
        self._props: dict[str, Any] = {}

    async def _create(self) -> T:
        """Create the remote object on the server."""
        # The first constructor param is always mediaPipeline or hub
        pipeline_or_hub = None
        for value in self._props.values():
            if isinstance(value, KurentoObject):
                pipeline_or_hub = value
                break

        if pipeline_or_hub is None:
            raise ValueError("No parent KurentoObject found in constructor params")

        client = pipeline_or_hub._client

        constructor_params = {}
        for key, value in self._props.items():
            constructor_params[key] = _flatten(value)

        result = await client._rpc.request("create", {
            "type": self._target_class.__name__,
            "constructorParams": constructor_params,
        })

        object_ref = str(result)
        obj = object.__new__(self._target_class)
        KurentoObject.__init__(obj, client, object_ref, self._target_class.__name__)
        client._register_object(object_ref, obj)
        return obj


class Event:
    """Base class for all Kurento events."""

    def __init__(self, source: Any = None, timestamp_millis: str = "", tags: Any = None) -> None:
        self.source = source
        self.timestamp_millis = timestamp_millis
        self.tags = tags


def _flatten(value: Any) -> Any:
    """Flatten a Python value for JSON-RPC transport."""
    if isinstance(value, KurentoObject):
        return value._object_ref
    if isinstance(value, Event):
        return value.__dict__
    if hasattr(value, 'to_dict'):
        return value.to_dict()
    if hasattr(value, 'value') and isinstance(value.value, str):
        # Enum
        return value.value
    if isinstance(value, list):
        return [_flatten(v) for v in value]
    if isinstance(value, dict):
        return {k: _flatten(v) for k, v in value.items()}
    return value


def _unflatten(value: Any) -> Any:
    """Unflatten a JSON-RPC result (basic pass-through for now)."""
    return value
