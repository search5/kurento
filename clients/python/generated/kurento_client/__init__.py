# This file is generated with Kurento Module Creator.
# Please don't edit.

"""Kurento Python Client"""

import importlib
import pkgutil

for _importer, _modname, _ispkg in pkgutil.iter_modules(__path__):
    if _ispkg:
        _mod = importlib.import_module(f'.{_modname}', __name__)
        for _attr in dir(_mod):
            if not _attr.startswith('_'):
                globals()[_attr] = getattr(_mod, _attr)
"""Kurento Python Client."""

from kurento_client.client import KurentoClient
from kurento_client.base import KurentoObject, AbstractBuilder, Event
from kurento_jsonrpc import JsonRpcError

__all__ = [
    "KurentoClient",
    "KurentoObject",
    "AbstractBuilder",
    "Event",
    "JsonRpcError",
]
