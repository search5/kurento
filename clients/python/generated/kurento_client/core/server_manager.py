# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.core.media_object import MediaObject

if TYPE_CHECKING:
    from kurento_client.core.server_info import ServerInfo
    from kurento_client.core.media_pipeline import MediaPipeline
    from kurento_client.core.object_created_event import ObjectCreatedEvent
    from kurento_client.core.object_destroyed_event import ObjectDestroyedEvent


class ServerManager(MediaObject):
    """This is a standalone object for managing the MediaServer"""

    async def get_info(self) -> ServerInfo:
        """Get Server information, version, modules, factories, etc"""
        return await self._invoke('getInfo')

    async def get_pipelines(self) -> list[MediaPipeline]:
        """Get All the pipelines available in the server"""
        return await self._invoke('getPipelines')

    async def get_sessions(self) -> list[str]:
        """Get All active sessions in the server"""
        return await self._invoke('getSessions')

    async def get_metadata(self) -> str:
        """Get Metadata stored in the server"""
        return await self._invoke('getMetadata')

    async def get_kmd(self, module_name: str) -> str:
        """Returns the kmd associated to a module
        :param module_name: Name of the module to get its kmd file
        :returns: The kmd file.
        """
        params: dict[str, Any] = {}
        params['moduleName'] = module_name
        return await self._invoke('getKmd', params)

    async def get_cpu_count(self) -> int:
        """Number of CPU cores that the media server can use. Linux processes can be configured to use only a subset of the cores that are available in the system, via the process affinity settings (**sched_setaffinity(2)**). With this method it is possible to know the number of cores that the media server can use in the machine where it is running. For example, it's possible to limit the core affinity inside a Docker container by running with a command such as *docker run --cpuset-cpus='0,1'*. Note that the return value represents the number of *logical* processing units available, i.e. CPU cores including Hyper-Threading.
        :returns: Number of CPU cores available for the media server.
        """
        return await self._invoke('getCpuCount')

    async def get_used_cpu(self, interval: int) -> float:
        """Average CPU usage of the server. This method measures the average CPU usage of the media server during the requested interval. Normally you will want to choose an interval between 1000 and 10000 ms. The returned value represents the global system CPU usage of the media server, as an average across all processing units (CPU cores).
        :param interval: Time to measure the average CPU usage, in milliseconds.
        :returns: CPU usage %.
        """
        params: dict[str, Any] = {}
        params['interval'] = interval
        return await self._invoke('getUsedCpu', params)

    async def get_used_memory(self) -> int:
        """Returns the amount of memory that the server is using, in KiB
        :returns: Used memory, in KiB.
        """
        return await self._invoke('getUsedMemory')

    async def add_object_created_listener(
        self,
        listener: Callable[[ObjectCreatedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`ObjectCreatedEvent`.

        :param listener: Callable invoked on each :class:`ObjectCreatedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('ObjectCreated', listener)

    async def remove_object_created_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`ObjectCreatedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_object_created_listener`.
        """
        await self._unsubscribe(subscription_id)

    async def add_object_destroyed_listener(
        self,
        listener: Callable[[ObjectDestroyedEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`ObjectDestroyedEvent`.

        :param listener: Callable invoked on each :class:`ObjectDestroyedEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('ObjectDestroyed', listener)

    async def remove_object_destroyed_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`ObjectDestroyedEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_object_destroyed_listener`.
        """
        await self._unsubscribe(subscription_id)

