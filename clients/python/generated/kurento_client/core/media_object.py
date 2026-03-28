# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

from kurento_client.base import KurentoObject

if TYPE_CHECKING:
    from kurento_client.core.media_pipeline import MediaPipeline
    from kurento_client.core.tag import Tag
    from kurento_client.core.error_event import ErrorEvent


class MediaObject(KurentoObject):
    """Base interface used to manage capabilities common to all Kurento elements. **Properties**

    - **id**: unique identifier assigned to this ``MediaObject`` at instantiation time. MediaPipeline IDs are generated with a GUID followed by suffix ``_kurento.MediaPipeline``. MediaElement IDs are also a GUID with suffix ``_kurento.{ElementType}`` and prefixed by parent's ID. ***MediaPipeline ID example*** ``907cac3a-809a-4bbe-a93e-ae7e944c5cae_kurento.MediaPipeline`` ***MediaElement ID example*** ``907cac3a-809a-4bbe-a93e-ae7e944c5cae_kurento.MediaPipeline/403da25a-805b-4cf1-8c55-f190588e6c9b_kurento.WebRtcEndpoint``

    - **name**: free text intended to provide a friendly name for this ``MediaObject``. Its default value is the same as the ID.

    - **tags**: key-value pairs intended for applications to associate metadata to this ``MediaObject`` instance.

    **Events**

    - **ErrorEvent**: reports asynchronous error events. It is recommended to always subscribe a listener to this event, as regular error from the pipeline will be notified through it, instead of through an exception when invoking a method.
    """

    async def get_media_pipeline(self) -> MediaPipeline:
        """Get MediaPipeline to which this ``MediaObject`` belongs. It returns itself when invoked for a pipeline object."""
        return await self._invoke('getMediaPipeline')

    async def get_parent(self) -> MediaObject:
        """Get Parent of this ``MediaObject``."""
        return await self._invoke('getParent')

    async def get_id(self) -> str:
        """Get Unique identifier of this ``MediaObject``."""
        return await self._invoke('getId')

    async def get_children(self) -> list[MediaObject]:
        """Get Children of this ``MediaObject``."""
        return await self._invoke('getChildren')

    async def get_name(self) -> str:
        """Get This ``MediaObject``'s name."""
        return await self._invoke('getName')

    async def set_name(self, name: str) -> None:
        """Set This ``MediaObject``'s name."""
        await self._invoke('setName', {'name': name})

    async def get_send_tags_in_events(self) -> bool:
        """Get Flag activating or deactivating sending the element's tags in fired events."""
        return await self._invoke('getSendTagsInEvents')

    async def set_send_tags_in_events(self, send_tags_in_events: bool) -> None:
        """Set Flag activating or deactivating sending the element's tags in fired events."""
        await self._invoke('setSendTagsInEvents', {'sendTagsInEvents': send_tags_in_events})

    async def get_creation_time(self) -> int:
        """Get ``MediaObject`` creation time in seconds since Epoch."""
        return await self._invoke('getCreationTime')

    async def add_tag(self, key: str, value: str) -> None:
        """Adds a new tag to this ``MediaObject``. If the tag is already present, it changes the value.
        :param key: Tag name.
        :param value: Value associated to this tag.
        """
        params: dict[str, Any] = {}
        params['key'] = key
        params['value'] = value
        return await self._invoke('addTag', params)

    async def remove_tag(self, key: str) -> None:
        """Removes an existing tag. Exists silently with no error if tag is not defined.
        :param key: Tag name to be removed
        """
        params: dict[str, Any] = {}
        params['key'] = key
        return await self._invoke('removeTag', params)

    async def get_tag(self, key: str) -> str:
        """Returns the value of given tag, or MEDIA_OBJECT_TAG_KEY_NOT_FOUND if tag is not defined.
        :param key: Tag key.
        :returns: The value associated to the given key.
        """
        params: dict[str, Any] = {}
        params['key'] = key
        return await self._invoke('getTag', params)

    async def get_tags(self) -> list[Tag]:
        """Returns all tags attached to this ``MediaObject``.
        :returns: An array containing all key-value pairs associated with this ``MediaObject``.
        """
        return await self._invoke('getTags')

    async def add_error_listener(
        self,
        listener: Callable[[ErrorEvent], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`ErrorEvent`.

        :param listener: Callable invoked on each :class:`ErrorEvent`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('Error', listener)

    async def remove_error_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`ErrorEvent` listener.

        :param subscription_id: Value returned by
            :meth:`add_error_listener`.
        """
        await self._unsubscribe(subscription_id)

