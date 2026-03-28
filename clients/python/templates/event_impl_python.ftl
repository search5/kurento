<#include "macros.ftm" >
${config.subfolder}/${module.name}/${toSnakeCase(event.name)}_event.py
# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any

<#if event.extends??>
from ${config.packageName}.${event.extends.module.name}.${toSnakeCase(event.extends.name)}_event import ${event.extends.name}Event
<#else>
from ${config.packageName}.base import Event
</#if>
<#assign imported = {}>
<#assign all_props = event.parentProperties + event.properties />
<#assign tc_imports = []>
<#list all_props as property>
<#if !isPrimitive(property.type.name) && !imported[property.type.name]??>
<#assign tc_imports = tc_imports + ["from ${pyModulePath(property.type)} import ${property.type.name}"]>
<#assign imported = imported + {property.type.name: true}>
</#if>
</#list>
<#if (tc_imports?size > 0)>
if TYPE_CHECKING:
<#list tc_imports as imp>
    ${imp}
</#list>
</#if>


class ${event.name}Event(<#if event.extends??>${event.extends.name}Event<#else>Event</#if>):
<#assign evDoc = "">
<#if event.doc?? && event.doc?has_content><#assign evDoc = htmlToRst(event.doc, "    ")></#if>
<#assign evParams = "">
<#if all_props?? && (all_props?size > 0)>
<#list all_props as param>
<#assign evParams = evParams + "\n    :param " + toSnakeCase(param.name) + ":">
<#if param.doc??><#assign evParams = evParams + " " + htmlToRst(param.doc)></#if>
</#list>
</#if>
<#assign evFull = evDoc + evParams>
<#if evFull?contains("\n")>
    """${evFull}
    """
<#else>
    """${evFull}"""
</#if>

    def __init__(self<#rt>
<#list event.parentProperties as property>, ${toSnakeCase(property.name)}: ${getPythonObjectType(property.type)}</#list><#rt>
<#list event.properties as property>, ${toSnakeCase(property.name)}: ${getPythonObjectType(property.type)}</#list>) -> None:
        super().__init__(<#rt>
<#assign first=true>
<#list event.parentProperties as property>
<#if first><#assign first=false><#else>, </#if>${toSnakeCase(property.name)}<#rt>
</#list>
)
<#list event.properties as property>
        self.${toSnakeCase(property.name)}: ${getPythonObjectType(property.type)} = ${toSnakeCase(property.name)}
</#list>
