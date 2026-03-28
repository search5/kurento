"""JSON-RPC 2.0 server over WebSocket.

Used for testing, mocking Kurento Media Server, or building proxy servers.
"""

from __future__ import annotations

import asyncio
import json
import logging
from typing import Any, Callable, Awaitable

import websockets
from websockets.asyncio.server import ServerConnection, serve

logger = logging.getLogger(__name__)

# Type alias for request handlers
RequestHandler = Callable[[str, dict[str, Any], 'JsonRpcSession'], Awaitable[Any]]


class JsonRpcSession:
    """Represents a connected client session."""

    def __init__(self, ws: ServerConnection, session_id: str) -> None:
        self._ws = ws
        self.session_id = session_id

    async def send_notification(self, method: str, params: dict[str, Any]) -> None:
        """Send a notification (no id) to the client."""
        message = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params,
        }
        await self._ws.send(json.dumps(message))

    async def send_event(
        self,
        object_ref: str,
        subscription_id: str,
        event_type: str,
        data: dict[str, Any],
    ) -> None:
        """Send an onEvent notification to the client."""
        await self.send_notification("onEvent", {
            "value": {
                "object": object_ref,
                "subscription": subscription_id,
                "type": event_type,
                "data": data,
            }
        })

    @property
    def is_open(self) -> bool:
        return self._ws.state.name == "OPEN"


class JsonRpcServer:
    """Async JSON-RPC 2.0 server over WebSocket.

    Usage::

        server = JsonRpcServer(host="localhost", port=8888, path="/kurento")

        @server.handler("create")
        async def on_create(method, params, session):
            return "new_object_id"

        await server.start()
        # ... server is running ...
        await server.stop()
    """

    def __init__(
        self,
        host: str = "localhost",
        port: int = 8888,
        path: str = "/kurento",
    ) -> None:
        self._host = host
        self._port = port
        self._path = path
        self._handlers: dict[str, RequestHandler] = {}
        self._sessions: dict[str, JsonRpcSession] = {}
        self._server: Any = None
        self._session_counter = 0

    def handler(self, method: str) -> Callable[[RequestHandler], RequestHandler]:
        """Decorator to register a handler for a JSON-RPC method."""
        def decorator(func: RequestHandler) -> RequestHandler:
            self._handlers[method] = func
            return func
        return decorator

    def set_handler(self, method: str, func: RequestHandler) -> None:
        """Register a handler for a JSON-RPC method."""
        self._handlers[method] = func

    async def start(self) -> None:
        """Start the WebSocket server."""
        self._server = await serve(
            self._handle_connection,
            self._host,
            self._port,
        )
        logger.info("JSON-RPC server listening on ws://%s:%d%s", self._host, self._port, self._path)

    async def stop(self) -> None:
        """Stop the server."""
        if self._server:
            self._server.close()
            await self._server.wait_closed()
            self._server = None
        self._sessions.clear()
        logger.info("JSON-RPC server stopped")

    async def _handle_connection(self, ws: ServerConnection) -> None:
        """Handle a new WebSocket connection."""
        self._session_counter += 1
        session_id = str(self._session_counter)
        session = JsonRpcSession(ws, session_id)
        self._sessions[session_id] = session

        logger.info("Client connected: session %s", session_id)

        try:
            async for raw in ws:
                try:
                    msg = json.loads(raw)
                except json.JSONDecodeError:
                    await self._send_error(ws, None, -32700, "Parse error")
                    continue
                await self._handle_message(ws, msg, session)
        except websockets.ConnectionClosed:
            pass
        finally:
            self._sessions.pop(session_id, None)
            logger.info("Client disconnected: session %s", session_id)

    async def _handle_message(
        self,
        ws: ServerConnection,
        msg: dict[str, Any],
        session: JsonRpcSession,
    ) -> None:
        """Process a JSON-RPC request."""
        req_id = msg.get("id")
        method = msg.get("method", "")
        params = msg.get("params", {})

        handler = self._handlers.get(method)
        if handler is None:
            await self._send_error(ws, req_id, -32601, f"Method not found: {method}")
            return

        try:
            result = await handler(method, params, session)
            await self._send_result(ws, req_id, result)
        except Exception as e:
            logger.exception("Error handling %s", method)
            await self._send_error(ws, req_id, -32000, str(e))

    async def _send_result(self, ws: ServerConnection, req_id: Any, result: Any) -> None:
        response = {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": result,
        }
        await ws.send(json.dumps(response))

    async def _send_error(
        self, ws: ServerConnection, req_id: Any, code: int, message: str
    ) -> None:
        response = {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": code, "message": message},
        }
        await ws.send(json.dumps(response))
