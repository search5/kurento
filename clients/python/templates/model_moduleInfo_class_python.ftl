<#if module.name == "core">
${config.subfolder}/${module.name}/kurento_module_info.py
<#else>
${config.subfolder}/${module.name}/${module.name?lower_case}_module_info.py
</#if>
# This file is generated with Kurento Module Creator.
# Please don't edit.


<#if module.name == "core">
class KurentoModuleInfo:
<#else>
class ${module.name?cap_first}ModuleInfo:
</#if>
    """Module info for runtime type resolution."""

    MODULE_NAME = '${module.name}'
    PACKAGE_NAME = '${config.packageName}.${module.name}'

    @staticmethod
    def get_package_name() -> str:
        return '${config.packageName}.${module.name}'
