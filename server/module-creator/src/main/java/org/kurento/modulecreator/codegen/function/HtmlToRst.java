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

import java.util.ArrayList;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import org.kurento.modulecreator.definition.ModuleDefinition;

import freemarker.template.TemplateMethodModelEx;
import freemarker.template.TemplateModelException;

/**
 * Converts HTML documentation from KMD files to RST-friendly plain text
 * suitable for Python docstrings.
 *
 * First applies SphinxLinks to resolve :rom:cls: etc., then converts
 * the resulting HTML+JavaDoc to clean RST text.
 */
public class HtmlToRst implements TemplateMethodModelEx {

  private final SphinxLinks sphinxLinks;

  public HtmlToRst(ModuleDefinition module) {
    this.sphinxLinks = new SphinxLinks(module);
  }

  @Override
  public Object exec(@SuppressWarnings("rawtypes") List arguments) throws TemplateModelException {

    if (arguments.isEmpty()) {
      return "";
    }

    String text = arguments.get(0).toString();
    if (text == null || text.isEmpty()) {
      return "";
    }

    // Optional indent parameter for docstring indentation
    String indent = "";
    if (arguments.size() > 1) {
      indent = arguments.get(1).toString();
    }

    // First pass: resolve Sphinx/RST roles via SphinxLinks
    try {
      java.util.ArrayList<Object> args = new java.util.ArrayList<>();
      args.add(text);
      text = sphinxLinks.exec(args).toString();
    } catch (Exception e) {
      // If SphinxLinks fails, continue with raw text
    }

    String result = convert(text);

    // Apply indentation if requested
    if (!indent.isEmpty()) {
      result = applyIndent(result, indent);
    }

    return result;
  }

  private String convert(String text) {
    String s = text;

    // {@link path text} → **text** (two-arg, in bold context)
    s = s.replaceAll("<strong>\\{@link\\s+[^\\s}]+\\s+([^}]+?)\\}</strong>", "**$1**");
    s = s.replaceAll("<b>\\{@link\\s+[^\\s}]+\\s+([^}]+?)\\}</b>", "**$1**");
    s = s.replaceAll("<strong>\\{@link\\s+#?([^}]+?)\\}</strong>", "**$1**");
    s = s.replaceAll("<b>\\{@link\\s+#?([^}]+?)\\}</b>", "**$1**");

    // {@link path text} → text (two-arg form)
    s = s.replaceAll("\\{@link\\s+[^\\s}]+\\s+([^}]+?)\\}", "$1");
    // {@link ClassName} → ClassName (one-arg form)
    s = s.replaceAll("\\{@link\\s+#?([^}]+?)\\}", "$1");

    // :rom: sphinx roles → plain text
    s = s.replaceAll(":rom:cls:`([^`]*?)<([^`]*?)>`", "$2");
    s = s.replaceAll(":rom:cls:`([^`]*?)`", "$1");
    s = s.replaceAll(":rom:evt:`([^`]*?)`", "$1");
    s = s.replaceAll(":rom:evnt:`([^`]*?)`", "$1");
    s = s.replaceAll(":rom:ref:`([^`]*?)`", "$1");
    s = s.replaceAll(":rom:attr:`([^`]*?)`", "$1");

    // Headings
    s = s.replaceAll("(?s)<h[1-6][^>]*>(.*?)</h[1-6]>", "\n**$1**\n");

    // Inline formatting — trim inner whitespace for valid RST
    // Pre-process: collapse whitespace inside inline tags
    s = s.replaceAll("(?s)<strong>\\s+", "<strong>");
    s = s.replaceAll("(?s)\\s+</strong>", "</strong>");
    s = s.replaceAll("(?s)<b>\\s+", "<b>");
    s = s.replaceAll("(?s)\\s+</b>", "</b>");
    s = s.replaceAll("(?s)<em>\\s+", "<em>");
    s = s.replaceAll("(?s)\\s+</em>", "</em>");
    s = s.replaceAll("(?s)<i>\\s+", "<i>");
    s = s.replaceAll("(?s)\\s+</i>", "</i>");
    s = s.replaceAll("(?s)<code>\\s+", "<code>");
    s = s.replaceAll("(?s)\\s+</code>", "</code>");
    // Now convert to RST markers
    s = s.replaceAll("(?s)<strong>(.*?)</strong>", "**$1**");
    s = s.replaceAll("(?s)<b>(.*?)</b>", "**$1**");
    s = s.replaceAll("(?s)<em>(.*?)</em>", "*$1*");
    s = s.replaceAll("(?s)<i>(.*?)</i>", "*$1*");
    s = s.replaceAll("(?s)<code>(.*?)</code>", "``$1``");

    // Links
    s = s.replaceAll("(?s)<a\\s+href=['\"]([^'\"]+)['\"][^>]*>(.*?)</a>", "$2 ($1)");

    // Block elements → newlines
    s = s.replaceAll("</?p[^>]*>", "\n");
    s = s.replaceAll("<br\\s*/?>", "\n");
    s = s.replaceAll("</?blockquote[^>]*>", "\n");
    s = s.replaceAll("</?div[^>]*>", "\n");
    s = s.replaceAll("(?s)<dt[^>]*>(.*?)</dt>", "**$1**");
    s = s.replaceAll("(?s)<dd[^>]*>(.*?)</dd>", "$1");
    s = s.replaceAll("</?dl>", "\n");
    s = s.replaceAll("<hr[^>]*>", "\n");

    // Process lists with nesting support
    s = processLists(s);

    // Remove remaining HTML tags
    s = s.replaceAll("<[^>]+>", "");

    // HTML entities
    s = s.replace("&lt;", "<");
    s = s.replace("&gt;", ">");
    s = s.replace("&amp;", "&");
    s = s.replace("&nbsp;", " ");

    // Clean up whitespace
    s = s.replaceAll("\\n[ \\t]+\\n", "\n\n");
    s = s.replaceAll("\\n{3,}", "\n\n");
    s = s.replaceAll("[ \\t]+\\n", "\n");

    return s.trim();
  }

  /**
   * Process nested HTML lists into RST-formatted bullet lists.
   * Flattens li content to single lines and handles nesting with indentation.
   */
  private String processLists(String text) {
    // First flatten all whitespace (li content becomes single line)
    String s = text.replaceAll("\\s*\\n\\s*", " ");

    // Re-insert newlines at list boundaries
    s = s.replaceAll("(</[ou]l>)", "\n$1\n");
    s = s.replaceAll("(<[ou]l[^>]*>)", "\n$1\n");
    s = s.replaceAll("(<li>)", "\n$1");
    s = s.replaceAll("(</li>)", "$1\n");

    // Convert to markers
    s = s.replaceAll("<ul[^>]*>", "<<LIST_START>>");
    s = s.replaceAll("<ol[^>]*>", "<<LIST_START>>");
    s = s.replaceAll("</ul>", "<<LIST_END>>");
    s = s.replaceAll("</ol>", "<<LIST_END>>");
    s = s.replaceAll("<li>\\s*", "<<LIST_ITEM>>");
    s = s.replaceAll("</li>", "");

    // Process markers with depth tracking
    String[] lines = s.split("\n");
    StringBuilder result = new StringBuilder();
    int depth = 0;

    for (String line : lines) {
      String trimmed = line.trim();

      if (trimmed.contains("<<LIST_START>>")) {
        depth++;
        trimmed = trimmed.replace("<<LIST_START>>", "");
      }
      if (trimmed.contains("<<LIST_END>>")) {
        depth--;
        if (depth < 0) depth = 0;
        trimmed = trimmed.replace("<<LIST_END>>", "");
      }

      if (trimmed.contains("<<LIST_ITEM>>")) {
        trimmed = trimmed.replace("<<LIST_ITEM>>", "");
        String indent = repeat(" ", (depth - 1) * 2);
        result.append("\n\n").append(indent).append("- ").append(trimmed.trim());
      } else if (!trimmed.isEmpty()) {
        result.append("\n").append(trimmed);
      } else {
        result.append("\n");
      }
    }

    return result.toString();
  }

  private String applyIndent(String text, String indent) {
    String[] lines = text.split("\n");
    if (lines.length == 0) return text;

    StringBuilder result = new StringBuilder(lines[0]);
    for (int i = 1; i < lines.length; i++) {
      result.append("\n");
      if (!lines[i].isEmpty()) {
        result.append(indent).append(lines[i]);
      }
    }
    return result.toString();
  }

  private static String repeat(String s, int count) {
    if (count <= 0) return "";
    StringBuilder sb = new StringBuilder();
    for (int i = 0; i < count; i++) {
      sb.append(s);
    }
    return sb.toString();
  }
}
