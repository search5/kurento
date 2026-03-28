# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.media_element import MediaElement



class Endpoint(MediaElement):
    """Base interface for all end points. An Endpoint is a MediaElement that allows Kurento to exchange media contents with external systems, supporting different transport protocols and mechanisms, such as RTP, WebRTC, HTTP(s), ``file://`` URLs, etc. An ``Endpoint`` may contain both sources and sinks for different media types, to provide bidirectional communication."""

