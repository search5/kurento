<#include "macros.ftm" >
${config.subfolder}/${module.name}/${toSnakeCase(remoteClass.name)}.py
# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Awaitable, Callable, Optional, Union

<#if remoteClass.extends??>
from ${pyModulePath(remoteClass.extends)} import ${remoteClass.extends.name}
<#else>
from ${config.packageName}.base import KurentoObject
</#if>
<#if !remoteClass.abstract && remoteClass.name != "MediaPipeline">
from ${config.packageName}.base import AbstractBuilder
</#if>

<#assign imported = {}>
<#if remoteClass.extends??><#assign imported = imported + {remoteClass.extends.name: true}></#if>
<#assign tc_imports = []>
<#list remoteClass.properties as property>
<#if !isPrimitive(property.type.name) && property.type.name != remoteClass.name && !imported[property.type.name]??>
<#assign tc_imports = tc_imports + ["from ${pyModulePath(property.type)} import ${property.type.name}"]>
<#assign imported = imported + {property.type.name: true}>
</#if>
</#list>
<#list remoteClass.methods as method>
<#list method.params as param>
<#if !isPrimitive(param.type.name) && param.type.name != remoteClass.name && !imported[param.type.name]??>
<#assign tc_imports = tc_imports + ["from ${pyModulePath(param.type)} import ${param.type.name}"]>
<#assign imported = imported + {param.type.name: true}>
</#if>
</#list>
<#if method.return?? && method.return.type??>
<#if !isPrimitive(method.return.type.name) && method.return.type.name != remoteClass.name && !imported[method.return.type.name]??>
<#assign tc_imports = tc_imports + ["from ${pyModulePath(method.return.type)} import ${method.return.type.name}"]>
<#assign imported = imported + {method.return.type.name: true}>
</#if>
</#if>
</#list>
<#if remoteClass.constructor?? && remoteClass.constructor.params??>
<#list remoteClass.constructor.params as param>
<#if !isPrimitive(param.type.name) && param.type.name != remoteClass.name && !imported[param.type.name]??>
<#assign tc_imports = tc_imports + ["from ${pyModulePath(param.type)} import ${param.type.name}"]>
<#assign imported = imported + {param.type.name: true}>
</#if>
</#list>
</#if>
<#list remoteClass.events as event>
<#assign tc_imports = tc_imports + ["from ${config.packageName}.${event.module.name}.${toSnakeCase(event.name)}_event import ${event.name}Event"]>
</#list>
<#if (tc_imports?size > 0)>
if TYPE_CHECKING:
<#list tc_imports as imp>
    ${imp}
</#list>
</#if>


class ${remoteClass.name}(<#if remoteClass.extends??>${remoteClass.extends.name}<#else>KurentoObject</#if>):
<#if remoteClass.doc?? && remoteClass.doc?has_content>
<#assign classDoc = htmlToRst(remoteClass.doc, "    ")>
<#if classDoc?contains("\n")>
    """${classDoc}
    """
<#else>
    """${classDoc}"""
</#if>
</#if>

<#list remoteClass.properties as property>
    async def get_${toSnakeCase(property.name)}(self) -> ${getPythonObjectType(property.type)}:
        """Get <#if property.doc??>${htmlToRst(property.doc?split("\n")[0])}</#if>"""
        return await self._invoke('get${property.name?cap_first}')

<#if !property.readOnly && !property.final>
    async def set_${toSnakeCase(property.name)}(self, ${toSnakeCase(property.name)}: ${getPythonObjectType(property.type)}) -> None:
        """Set <#if property.doc??>${htmlToRst(property.doc?split("\n")[0])}</#if>"""
        await self._invoke('set${property.name?cap_first}', {'${property.name}': ${toSnakeCase(property.name)}})

</#if>
</#list>
<#list remoteClass.methods as method>
    async def ${toSnakeCase(method.name)}(self<#rt>
<#list method.params as param>, ${toSnakeCase(param.name)}: <#if param.optional>Optional[${getPythonObjectType(param.type)}] = None<#else>${getPythonObjectType(param.type)}</#if></#list>) -> <#if method.return??>${getPythonObjectType(method.return.type)}<#else>None</#if>:
<#assign methodDoc = "">
<#if method.doc?? && method.doc?has_content><#assign methodDoc = htmlToRst(method.doc, "        ")></#if>
<#assign paramDocs = "">
<#if method.params?? && (method.params?size > 0)>
<#list method.params as param>
<#assign paramDocs = paramDocs + "\n        :param " + toSnakeCase(param.name) + ":">
<#if param.doc??><#assign paramDocs = paramDocs + " " + htmlToRst(param.doc)></#if>
</#list>
</#if>
<#assign retDoc = "">
<#if method.return?? && method.return.doc??>
<#assign retDoc = "\n        :returns: " + htmlToRst(method.return.doc)>
</#if>
<#assign fullDoc = methodDoc + paramDocs + retDoc>
<#if fullDoc?contains("\n")>
        """${fullDoc}
        """
<#else>
        """${fullDoc}"""
</#if>
<#if (method.params?size > 0)>
        params: dict[str, Any] = {}
<#list method.params as param>
<#if param.optional>
        if ${toSnakeCase(param.name)} is not None:
            params['${param.name}'] = ${toSnakeCase(param.name)}
<#else>
        params['${param.name}'] = ${toSnakeCase(param.name)}
</#if>
</#list>
        return await self._invoke('${method.name}', params)
<#else>
        return await self._invoke('${method.name}')
</#if>

</#list>
<#list remoteClass.events as event>
    async def add_${toSnakeCase(event.name)}_listener(
        self,
        listener: Callable[[${event.name}Event], Union[Awaitable[None], None]],
    ) -> str:
        """
        Add a listener for event :class:`${event.name}Event`.

        :param listener: Callable invoked on each :class:`${event.name}Event`.
        :returns: Subscription identifier.
        """
        return await self._subscribe('${event.name}', listener)

    async def remove_${toSnakeCase(event.name)}_listener(self, subscription_id: str) -> None:
        """
        Remove a previously registered :class:`${event.name}Event` listener.

        :param subscription_id: Value returned by
            :meth:`add_${toSnakeCase(event.name)}_listener`.
        """
        await self._unsubscribe(subscription_id)

</#list>
<#if !remoteClass.abstract && remoteClass.name != "MediaPipeline">

    class Builder(AbstractBuilder['${remoteClass.name}']):
        """Creates a Builder for :class:`${remoteClass.name}`."""

        def __init__(self<#rt>
<#assign first=true>
<#list remoteClass.constructor.params as param>
<#if !param.optional>
<#if first><#assign first=false></#if>, ${toSnakeCase(param.name)}: ${getPythonObjectType(param.type)}<#rt>
</#if>
</#list>
) -> None:
            super().__init__(${remoteClass.name}, ${toSnakeCase(remoteClass.constructor.params[0].name)})
<#list remoteClass.constructor.params as param>
<#if !param.optional>
            self._props['${param.name}'] = ${toSnakeCase(param.name)}
</#if>
</#list>

<#list remoteClass.constructor.params as param>
<#if param.optional>
<#if param.type.name != "boolean">
        def with_${toSnakeCase(param.name)}(self, ${toSnakeCase(param.name)}: ${getPythonObjectType(param.type)}) -> ${remoteClass.name}.Builder:
            """Sets a value for ``${param.name}`` in Builder for :class:`${remoteClass.name}`."""
            self._props['${param.name}'] = ${toSnakeCase(param.name)}
            return self

<#else>
        def ${toSnakeCase(param.name)}(self) -> ${remoteClass.name}.Builder:
            """<#if param.doc??>${htmlToRst(param.doc?split("\n")[0])}</#if>"""
            self._props['${param.name}'] = True
            return self

</#if>
</#if>
</#list>
        async def build(self) -> ${remoteClass.name}:
            return await self._create()

</#if>
