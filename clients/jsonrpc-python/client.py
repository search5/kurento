"""JSON-RPC 2.0 client over WebSocket for Kurento Media Server."""

from __future__ import annotations

import asyncio
import json
import logging
from typing import Any, Callable

import websockets
from websockets.asyncio.client import ClientConnection

logger = logging.getLogger(__name__)


class JsonRpcError(Exception):
    """Error returned by the JSON-RPC server."""

    def __init__(self, code: int, message: str, data: Any = None) -> None:
        self.code = code
        self.message = message
        self.data = data
        super().__init__(f"[{code}] {message}")


class JsonRpcClient:
    """Async JSON-RPC 2.0 client over WebSocket."""

    def __init__(self, url: str) -> None:
        self._url = url
        self._ws: ClientConnection | None = None
        self._request_id = 0
        self._pending: dict[int, asyncio.Future[Any]] = {}
        self._notification_handler: Callable[[str, dict[str, Any]], None] | None = None
        self._recv_task: asyncio.Task[None] | None = None
        self._closed = False

    async def connect(self) -> None:
        """Establish WebSocket connection."""
        self._ws = await websockets.connect(self._url)
        self._closed = False
        self._recv_task = asyncio.create_task(self._recv_loop())
        logger.info("Connected to %s", self._url)

    async def close(self) -> None:
        """Close the WebSocket connection."""
        self._closed = True
        if self._recv_task:
            self._recv_task.cancel()
            try:
                await self._recv_task
            except asyncio.CancelledError:
                pass
            self._recv_task = None
        if self._ws:
            await self._ws.close()
            self._ws = None
        # Reject all pending requests
        for future in self._pending.values():
            if not future.done():
                future.set_exception(ConnectionError("Connection closed"))
        self._pending.clear()
        logger.info("Disconnected from %s", self._url)

    @property
    def is_closed(self) -> bool:
        return self._closed

    def set_notification_handler(
        self, handler: Callable[[str, dict[str, Any]], None]
    ) -> None:
        """Set handler for server-initiated notifications (e.g., onEvent)."""
        self._notification_handler = handler

    async def request(self, method: str, params: dict[str, Any] | None = None) -> Any:
        """Send a JSON-RPC request and await the response."""
        if self._ws is None or self._closed:
            raise ConnectionError("Not connected")

        self._request_id += 1
        req_id = self._request_id

        message = {
            "jsonrpc": "2.0",
            "id": req_id,
            "method": method,
        }
        if params is not None:
            message["params"] = params

        future: asyncio.Future[Any] = asyncio.get_event_loop().create_future()
        self._pending[req_id] = future

        raw = json.dumps(message)
        logger.debug(">>> %s", raw)
        await self._ws.send(raw)

        return await future

    async def _recv_loop(self) -> None:
        """Background task: read messages from WebSocket."""
        try:
            assert self._ws is not None
            async for raw in self._ws:
                logger.debug("<<< %s", raw)
                try:
                    msg = json.loads(raw)
                except json.JSONDecodeError:
                    logger.warning("Invalid JSON received: %s", raw)
                    continue
                self._handle_message(msg)
        except websockets.ConnectionClosed:
            if not self._closed:
                logger.warning("WebSocket connection lost")
        except asyncio.CancelledError:
            pass

    def _handle_message(self, msg: dict[str, Any]) -> None:
        """Dispatch a parsed JSON-RPC message."""
        if "id" in msg and msg["id"] is not None:
            # Response to a request
            req_id = msg["id"]
            future = self._pending.pop(req_id, None)
            if future is None:
                logger.warning("Response for unknown request id: %s", req_id)
                return
            if "error" in msg:
                err = msg["error"]
                future.set_exception(
                    JsonRpcError(
                        err.get("code", -1),
                        err.get("message", "Unknown error"),
                        err.get("data"),
                    )
                )
            else:
                future.set_result(msg.get("result"))
        else:
            # Server notification
            method = msg.get("method", "")
            params = msg.get("params", {})
            if self._notification_handler:
                try:
                    self._notification_handler(method, params)
                except Exception:
                    logger.exception("Error in notification handler")
