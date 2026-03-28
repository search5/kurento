"""Demo JSON-RPC server with echo handler.

Usage::

    python -m kurento_jsonrpc.demo.server
    python -m kurento_jsonrpc.demo.server --host 0.0.0.0 --port 9090
"""

from __future__ import annotations

import argparse
import asyncio
import logging

from kurento_jsonrpc.server import JsonRpcServer
from kurento_jsonrpc.demo.echo_handler import echo_handler


async def main(host: str, port: int) -> None:
    server = JsonRpcServer(host=host, port=port, path="/jsonrpc")

    # Register echo handler for all methods
    for method in ("echo", "ping", "create", "invoke", "release", "subscribe", "unsubscribe"):
        server.set_handler(method, echo_handler)

    await server.start()
    print(f"Demo JSON-RPC server running on ws://{host}:{port}/jsonrpc")
    print("Press Ctrl+C to stop")

    try:
        await asyncio.Future()  # run forever
    except asyncio.CancelledError:
        pass
    finally:
        await server.stop()


def cli() -> None:
    parser = argparse.ArgumentParser(description="Demo JSON-RPC server")
    parser.add_argument("--host", default="localhost", help="Bind address (default: localhost)")
    parser.add_argument("--port", type=int, default=8888, help="Port (default: 8888)")
    parser.add_argument("--verbose", "-v", action="store_true", help="Enable debug logging")
    args = parser.parse_args()

    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )

    asyncio.run(main(args.host, args.port))


if __name__ == "__main__":
    cli()
