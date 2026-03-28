/*
 * (C) Copyright 2016 Kurento (http://kurento.org/)
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 *   http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software
 * distributed under the License is distributed on an "AS IS" BASIS,
 * WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
 * See the License for the specific language governing permissions and
 * limitations under the License.
 *
 */
package org.kurento.modulecreator.codegen.function;

import java.util.List;

import org.kurento.modulecreator.definition.Return;
import org.kurento.modulecreator.definition.Type;
import org.kurento.modulecreator.definition.TypeRef;

import freemarker.ext.beans.StringModel;
import freemarker.template.TemplateMethodModelEx;
import freemarker.template.TemplateModelException;

public class PythonObjectType implements TemplateMethodModelEx {

  @Override
  public Object exec(@SuppressWarnings("rawtypes") List arguments) throws TemplateModelException {

    Object type = arguments.get(0);

    if (type instanceof StringModel) {
      type = ((StringModel) type).getWrappedObject();
      if (type instanceof Return) {
        type = ((Return) type).getType();
      }
    }

    if (type == null) {
      return "None";
    }

    if (type instanceof TypeRef) {
      TypeRef typeRef = (TypeRef) type;
      if (typeRef.isList()) {
        return "list[" + getTypeAsString(typeRef.getType()) + "]";
      } else if (typeRef.isMap()) {
        return "dict[str, " + getTypeAsString(typeRef.getType()) + "]";
      } else {
        return getTypeAsString(typeRef.getType());
      }
    }

    if (type instanceof Type) {
      return getTypeAsString((Type) type);
    }

    if (type instanceof String) {
      return getTypeAsString((String) type);
    }

    return type;
  }

  private String getTypeAsString(Type type) {
    String typeName = type.getName();
    String result = getTypeAsString(typeName);
    if (result != null) {
      return result;
    }
    return typeName;
  }

  private String getTypeAsString(String typeName) {
    if (typeName.equals("String")) {
      return "str";
    } else if (typeName.equals("boolean")) {
      return "bool";
    } else if (typeName.equals("int") || typeName.equals("int64")) {
      return "int";
    } else if (typeName.equals("float") || typeName.equals("double")) {
      return "float";
    }
    return null;
  }
}
