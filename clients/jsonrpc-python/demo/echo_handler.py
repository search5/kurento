"""Echo JSON-RPC handler — returns the request params as-is."""

from __future__ import annotations

import logging
from typing import Any

from kurento_jsonrpc.server import JsonRpcSession

logger = logging.getLogger(__name__)


async def echo_handler(method: str, params: dict[str, Any], session: JsonRpcSession) -> Any:
    """Echo handler: returns whatever params it receives.

    Useful for testing JSON-RPC connectivity and message round-trips.
    """
    logger.debug("Request method: %s", method)
    logger.debug("Request params: %s", params)
    return params
