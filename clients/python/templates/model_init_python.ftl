<#include "macros.ftm" >
${config.subfolder}/${module.name}/__init__.py
# This file is generated with Kurento Module Creator.
# Please don't edit.

"""${config.packageName}.${module.name} module"""

<#list module.remoteClasses as rc>
from ${config.packageName}.${module.name}.${toSnakeCase(rc.name)} import ${rc.name}
</#list>
<#list module.complexTypes as ct>
from ${config.packageName}.${module.name}.${toSnakeCase(ct.name)} import ${ct.name}
</#list>
<#list module.events as ev>
from ${config.packageName}.${module.name}.${toSnakeCase(ev.name)}_event import ${ev.name}Event
</#list>
