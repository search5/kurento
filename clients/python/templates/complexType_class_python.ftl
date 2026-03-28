<#include "macros.ftm" >
${config.subfolder}/${module.name}/${toSnakeCase(complexType.name)}.py
# This file is generated with Kurento Module Creator.
# Please don't edit.

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Optional

<#if complexType.typeFormat == "REGISTER">
<#if complexType.extends??>
from ${pyModulePath(complexType.extends)} import ${complexType.extends.name}
</#if>
<#assign imported = {}>
<#if complexType.extends??><#assign imported = imported + {complexType.extends.name: true}></#if>
<#assign all_props = complexType.parentProperties + complexType.properties />
<#assign tc_imports = []>
<#list all_props as property>
<#if !isPrimitive(property.type.name) && property.type.name != complexType.name && !imported[property.type.name]??>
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


class ${complexType.name}<#if complexType.extends??>(${complexType.extends.name})</#if>:
<#if complexType.doc?? && complexType.doc?has_content>
<#assign ctDoc = htmlToRst(complexType.doc, "    ")>
<#if ctDoc?contains("\n")>
    """${ctDoc}
    """
<#else>
    """${ctDoc}"""
</#if>
</#if>

    def __init__(self<#rt>
<#list complexType.parentProperties as property>
<#if !property.optional>, ${toSnakeCase(property.name)}: ${getPythonObjectType(property.type)}</#if><#rt>
</#list>
<#list complexType.properties as property>
<#if !property.optional>, ${toSnakeCase(property.name)}: ${getPythonObjectType(property.type)}</#if><#rt>
</#list>
<#list complexType.parentProperties as property>
<#if property.optional>, ${toSnakeCase(property.name)}: Optional[${getPythonObjectType(property.type)}] = None</#if><#rt>
</#list>
<#list complexType.properties as property>
<#if property.optional>, ${toSnakeCase(property.name)}: Optional[${getPythonObjectType(property.type)}] = None</#if><#rt>
</#list>
) -> None:
<#if complexType.extends??>
        super().__init__(<#rt>
<#assign first=true>
<#list complexType.parentProperties as property>
<#if first><#assign first=false><#else>, </#if>${toSnakeCase(property.name)}=${toSnakeCase(property.name)}<#rt>
</#list>
)
</#if>
<#list complexType.properties as property>
        self.${toSnakeCase(property.name)}: <#if property.optional>Optional[${getPythonObjectType(property.type)}]<#else>${getPythonObjectType(property.type)}</#if> = ${toSnakeCase(property.name)}
</#list>

    def to_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {}
<#if complexType.extends??>
        result.update(super().to_dict())
</#if>
<#list complexType.properties as property>
<#if property.optional>
        if self.${toSnakeCase(property.name)} is not None:
            result['${property.name}'] = self.${toSnakeCase(property.name)}
<#else>
        result['${property.name}'] = self.${toSnakeCase(property.name)}
</#if>
</#list>
        return result

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> ${complexType.name}:
        return cls(
<#list all_props as property>
            ${toSnakeCase(property.name)}=data.get('${property.name}')<#if property_has_next>,</#if>
</#list>
        )

<#else>
from enum import Enum


class ${complexType.name}(str, Enum):
<#if complexType.doc?? && complexType.doc?has_content>
<#assign ctDoc = htmlToRst(complexType.doc, "    ")>
<#if ctDoc?contains("\n")>
    """${ctDoc}
    """
<#else>
    """${ctDoc}"""
</#if>
</#if>
<#list complexType.values as value>
    ${value} = '${value}'
</#list>
</#if>
