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

import freemarker.template.TemplateMethodModelEx;
import freemarker.template.TemplateModelException;

public class ToSnakeCase implements TemplateMethodModelEx {

  @Override
  public Object exec(@SuppressWarnings("rawtypes") List arguments) throws TemplateModelException {

    String name = arguments.get(0).toString();

    // Convert CamelCase to snake_case
    // Step 1: Insert _ between lowercase/digit and uppercase: "getTag" → "get_Tag"
    // Step 2: Insert _ between multi-uppercase and uppercase+lowercase: "RTCStats" → "RTC_Stats"
    //         But only when 3+ consecutive uppercase: "RTC" stays together
    String result = name
        .replaceAll("([a-z0-9])([A-Z])", "$1_$2")
        .replaceAll("([A-Z]{2,})([A-Z][a-z])", "$1_$2")
        .toLowerCase();

    return result;
  }
}
