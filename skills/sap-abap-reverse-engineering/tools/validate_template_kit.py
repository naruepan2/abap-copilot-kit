#!/usr/bin/env python3
"""Structural validation for the reverse-engineering template kit.

Checks the canonical template, extended evidence schema, and the paired sample
Markdown/HTML files. This is a *structural* check only: it does not judge whether
the analysis inside a document is correct or whether evidence is genuine.
"""
from __future__ import annotations

import hashlib
from html import unescape as html_unescape
from html.parser import HTMLParser
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "templates" / "technical-specification.md"
SAMPLES = ROOT / "templates" / "samples"
SAMPLE_MD = SAMPLES / "technical-specification-sample.md"
SAMPLE_HTML = SAMPLES / "technical-specification-sample.html"
SAMPLE_DOCX = SAMPLES / "technical-specification-sample.docx"
SAMPLE_MODEL = SAMPLES / "evidence-model.json"
SCHEMA = ROOT / "schemas" / "evidence-model.schema.json"
EXPORT_DOCX = ROOT / "tools" / "export_docx.py"
REFERENCE_DOCX = ROOT / "templates" / "word" / "reference.docx"
MAKE_REFERENCE = ROOT / "tools" / "make_reference_docx.py"

failures: list[str] = []
notes: list[str] = []


def check(condition: bool, message: str) -> None:
    if not condition:
        failures.append(message)


MOJIBAKE_MARKERS = ("\u00c3", "\u00e2\u20ac", "\u0e42\u20ac", "\u0e23\u2014", "\ufffd")
PLACEHOLDER_RE = re.compile(r"\{\{[A-Z_][A-Z0-9_]*\}\}")
EVIDENCE_RE = re.compile(r"\bEV-\d{3}\b")
MERMAID_START_RE = re.compile(
    r"(?im)^\s*(?:flowchart\b|graph(?:\s|$)|sequenceDiagram\b|erDiagram\b|"
    r"classDiagram\b|stateDiagram(?:-v2)?\b|journey\b|gantt\b|pie\b|"
    r"quadrantChart\b|requirementDiagram\b|gitGraph\b|mindmap\b|timeline\b|"
    r"zenuml\b|sankey-beta\b|xychart-beta\b|block-beta\b|packet-beta\b|"
    r"kanban\b|architecture-beta\b|C4(?:Context|Container|Component|Dynamic|Deployment)\b|"
    r"radar-beta\b)"
)


def evidence_register_ids(text: str) -> set[str]:
    html_without_comments = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    heading = re.search(
        r'<h([1-6])\b(?=[^>]*\bid\s*=\s*(?:["\']appD["\']|appD(?=[\s>])))[^>]*>',
        html_without_comments,
        re.I,
    )
    if not heading:
        return set()
    level = int(heading.group(1))
    rest = html_without_comments[heading.end():]
    boundary = re.search(rf"<h[1-{level}]\b|</article>", rest, re.I)
    section = rest[:boundary.start()] if boundary else rest
    rows = re.findall(r"<tr\b[^>]*>.*?</tr>", section, re.S | re.I)
    return set(EVIDENCE_RE.findall("\n".join(rows)))


class _DeliveredHTML(HTMLParser):
    """Collect visible evidence references and section headings, ignoring script/style text."""
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_script = 0
        self.in_appd = 0
        self.appd_level = 0
        self.in_row = 0
        self.in_fsd_heading = False
        self.visible: list[str] = []
        self.row_text: list[str] = []
        self.registered: set[str] = set()
        self.headings: dict[str, list[str]] = {"th": [], "en": []}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        style = (a.get("style") or "").replace(" ", "").lower()
        if tag in {"script", "style", "template", "noscript"}: self.in_script += 1
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            level = int(tag[1])
            if a.get("id", "").lower() == "appd": self.in_appd = 1; self.appd_level = level
            elif self.in_appd and level <= self.appd_level: self.in_appd = 0
        if self.in_appd and tag == "tr": self.in_row = 1; self.row_text = []
        if tag == "article" and a.get("data-doc") == "fsd": self._fsd_lang = a.get("data-lang")
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"} and getattr(self, "_fsd_lang", None): self.in_fsd_heading = True; self._heading = []

    def handle_endtag(self, tag: str) -> None:
        if tag in {"script", "style", "template", "noscript"} and self.in_script: self.in_script -= 1
        if tag == "tr" and self.in_row:
            self.registered.update(EVIDENCE_RE.findall("".join(self.row_text))); self.in_row = 0
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            if self.in_fsd_heading:
                lang = getattr(self, "_fsd_lang", None)
                if lang in self.headings: self.headings[lang].append("".join(self._heading))
                self.in_fsd_heading = False
        if tag == "article": self._fsd_lang = None

    def handle_data(self, data: str) -> None:
        if not self.in_script:
            self.visible.append(data)
            if self.in_row: self.row_text.append(data)
            if self.in_fsd_heading: self._heading.append(data)


def inspect_delivered_html(text: str) -> _DeliveredHTML:
    parsed = _DeliveredHTML()
    parsed.feed(text)
    return parsed


def _html_attr(attrs: str, name: str) -> str:
    match = re.search(
        rf"(?:^|\s){re.escape(name)}\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>]+))",
        attrs,
        re.I,
    )
    return next((value for value in match.groups() if value is not None), "") if match else ""


def _has_class(attrs: str, name: str) -> bool:
    return name.lower() in _html_attr(attrs, "class").lower().split()


def _plain_html(block: str) -> str:
    return html_unescape(re.sub(r"<[^>]+>", "", block)).strip()


def _mermaid_source(block: str) -> bool:
    return bool(_plain_html(block)) and bool(MERMAID_START_RE.search(_plain_html(block)))


def mermaid_source_stats(text: str) -> tuple[int, int, int]:
    """Count Mermaid sources, labelled sources and runtime-marked sources."""
    active = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    details: list[tuple[int, int, bool]] = []
    for match in re.finditer(r"<details\b[^>]*>(.*?)</details\s*>", active, re.S | re.I):
        summary = re.search(r"<summary\b[^>]*>(.*?)</summary\s*>", match.group(1), re.S | re.I)
        summary_text = _plain_html(summary.group(1)) if summary else ""
        label = bool(re.search(r"\b(?:mermaid|diagram|graph|flowchart|flow)\b|แผนภาพ|ไดอะแกรม|กราฟ|ผัง", summary_text, re.I))
        details.append((match.start(), match.end(), label))

    sources = labelled = runtime_sources = 0
    for match in re.finditer(r"<pre\b(?P<attrs>[^>]*)>(?P<body>.*?)</pre\s*>", active, re.S | re.I):
        body = match.group("body")
        parent = next((item for item in details if item[0] < match.start() < item[1]), None)
        has_label = bool(parent and parent[2])
        has_mermaid_class = _has_class(match.group("attrs"), "mermaid")
        is_mermaid = (
            has_mermaid_class
            or _mermaid_source(body)
            or bool(has_label and _plain_html(body))
        )
        if is_mermaid and _plain_html(body):
            sources += 1
            labelled += int(has_label)
            runtime_sources += int(has_mermaid_class)

    # Mermaid can also use a raw <div class=mermaid> source. Match class tokens
    # from parsed attribute text so quoting, unquoted values and spacing around
    # '=' do not change the result. A nested <pre> is already counted above.
    raw_source_re = re.compile(
        r"<(?P<tag>[a-z][\w:-]*)\b(?P<attrs>[^>]*)>(?P<body>.*?)</(?P=tag)\s*>",
        re.S | re.I,
    )
    for match in raw_source_re.finditer(active):
        if match.group("tag").lower() == "pre" or not _has_class(match.group("attrs"), "mermaid"):
            continue
        body = match.group("body")
        if re.search(r"<pre\b", body, re.I) or not _plain_html(body):
            continue
        sources += 1
        runtime_sources += 1
        parent = next((item for item in details if item[0] < match.start() < item[1]), None)
        labelled += int(bool(parent and parent[2]))
    return sources, labelled, runtime_sources


def mermaid_static_svg_count(text: str) -> int:
    active = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    count = 0
    for figure in re.finditer(r"<figure\b(?P<attrs>[^>]*)>(?P<body>.*?)</figure\s*>", active, re.S | re.I):
        if not _has_class(figure.group("attrs"), "mermaid-static"):
            continue
        for svg in re.finditer(r"<svg\b([^>]*)>(.*?)</svg\s*>", figure.group("body"), re.S | re.I):
            if _svg_has_drawable(svg.group(2), svg.group(1)):
                count += 1
    return count


def _svg_style_declarations(attrs: str) -> dict[str, str]:
    style = _html_attr(attrs, "style")
    declarations = {}
    for declaration in style.split(";"):
        if ":" in declaration:
            key, value = declaration.split(":", 1)
            declarations[key.strip().lower()] = value.split("!important", 1)[0].strip().lower()
    return declarations


def _svg_hidden(attrs: str) -> bool:
    declarations = _svg_style_declarations(attrs)
    opacity = _html_attr(attrs, "opacity").lower() or declarations.get("opacity", "")
    return (bool(re.fullmatch(r"0+(?:\.0+)?", opacity))
            or _html_attr(attrs, "display").lower() == "none"
            or _html_attr(attrs, "visibility").lower() == "hidden"
            or declarations.get("display") == "none"
            or declarations.get("visibility") == "hidden")


def _svg_paint(attrs: str, name: str, inherited: str) -> str:
    return (_html_attr(attrs, name).lower()
            or _svg_style_declarations(attrs).get(name, inherited))


def _svg_visible(
    attrs: str,
    inherited_fill: str,
    inherited_stroke: str,
    inherited_fill_opacity: str,
    inherited_stroke_opacity: str,
    inherited_stroke_width: str,
) -> bool:
    if _svg_hidden(attrs):
        return False
    fill = _svg_paint(attrs, "fill", inherited_fill)
    stroke = _svg_paint(attrs, "stroke", inherited_stroke)
    fill_opacity = _svg_paint(attrs, "fill-opacity", inherited_fill_opacity)
    stroke_opacity = _svg_paint(attrs, "stroke-opacity", inherited_stroke_opacity)
    stroke_width = _svg_paint(attrs, "stroke-width", inherited_stroke_width)
    fill_visible = fill != "none" and _svg_number(fill_opacity) != 0
    stroke_visible = (stroke != "none" and _svg_number(stroke_opacity) != 0
                      and _svg_number(stroke_width) != 0)
    return fill_visible or stroke_visible


def _svg_in_hidden_group(position: int, hidden_groups: list[tuple[int, int]]) -> bool:
    return any(start <= position < end for start, end in hidden_groups)


def _svg_number(value: str) -> float | None:
    match = re.match(r"\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?)", value, re.I)
    return float(match.group(1)) if match else None


def _svg_has_drawable(body: str, svg_attrs: str = "") -> bool:
    if _svg_hidden(svg_attrs):
        return False
    body = re.sub(
        r"<(?P<tag>defs|symbol|clippath|mask|marker|pattern)\b[^>]*>.*?</(?P=tag)\s*>",
        "",
        body,
        flags=re.S | re.I,
    )
    root_fill = _svg_paint(svg_attrs, "fill", "black")
    root_stroke = _svg_paint(svg_attrs, "stroke", "none")
    root_fill_opacity = _svg_paint(svg_attrs, "fill-opacity", "1")
    root_stroke_opacity = _svg_paint(svg_attrs, "stroke-opacity", "1")
    root_stroke_width = _svg_paint(svg_attrs, "stroke-width", "1")
    group_stack: list[tuple[int, bool, str, str, str, str, str]] = []
    group_ranges: list[tuple[int, int, bool, str, str, str, str, str]] = []
    hidden_groups: list[tuple[int, int]] = []
    for group in re.finditer(r"<(\/?)g\b([^>]*)>", body, re.I):
        if group.group(1):
            if group_stack:
                start, hidden, fill, stroke, fill_opacity, stroke_opacity, stroke_width = group_stack.pop()
                group_ranges.append((start, group.end(), hidden, fill, stroke,
                                     fill_opacity, stroke_opacity, stroke_width))
                if hidden:
                    hidden_groups.append((start, group.end()))
        elif not group.group(2).rstrip().endswith("/"):
            attrs = group.group(2)
            parent_hidden = group_stack[-1][1] if group_stack else False
            parent_fill = group_stack[-1][2] if group_stack else root_fill
            parent_stroke = group_stack[-1][3] if group_stack else root_stroke
            parent_fill_opacity = group_stack[-1][4] if group_stack else root_fill_opacity
            parent_stroke_opacity = group_stack[-1][5] if group_stack else root_stroke_opacity
            parent_stroke_width = group_stack[-1][6] if group_stack else root_stroke_width
            group_stack.append((
                group.start(), parent_hidden or _svg_hidden(attrs),
                _svg_paint(attrs, "fill", parent_fill), _svg_paint(attrs, "stroke", parent_stroke),
                _svg_paint(attrs, "fill-opacity", parent_fill_opacity),
                _svg_paint(attrs, "stroke-opacity", parent_stroke_opacity),
                _svg_paint(attrs, "stroke-width", parent_stroke_width),
            ))
    for start, hidden, fill, stroke, fill_opacity, stroke_opacity, stroke_width in group_stack:
        group_ranges.append((start, len(body), hidden, fill, stroke,
                             fill_opacity, stroke_opacity, stroke_width))
        if hidden:
            hidden_groups.append((start, len(body)))

    def inherited_style(position: int) -> tuple[str, str, str, str, str]:
        containing = [group for group in group_ranges if group[0] <= position < group[1]]
        if not containing:
            return root_fill, root_stroke, root_fill_opacity, root_stroke_opacity, root_stroke_width
        innermost = max(containing, key=lambda group: group[0])
        return innermost[3], innermost[4], innermost[5], innermost[6], innermost[7]

    for element in re.finditer(r"<(path|rect|circle|ellipse|line|polyline|polygon|image|use)\b([^>]*)/?>", body, re.I):
        tag = element.group(1).lower()
        attrs = element.group(2)
        inherited = inherited_style(element.start())
        if (_svg_in_hidden_group(element.start(), hidden_groups)
                or not _svg_visible(attrs, *inherited)):
            continue
        values = {name: _html_attr(attrs, name).strip() for name in
                  ("d", "width", "height", "r", "rx", "ry", "x1", "y1", "x2", "y2", "points", "href", "xlink:href")}
        if tag == "path" and values["d"]:
            return True
        if (tag == "rect" and (_svg_number(values["width"]) or 0) > 0
                and (_svg_number(values["height"]) or 0) > 0):
            return True
        if tag == "circle" and (_svg_number(values["r"]) or 0) > 0:
            return True
        if (tag == "ellipse" and (_svg_number(values["rx"]) or 0) > 0
                and (_svg_number(values["ry"]) or 0) > 0):
            return True
        if tag == "line" and all(_svg_number(values[key]) is not None for key in ("x1", "y1", "x2", "y2")):
            line_stroke = _svg_paint(attrs, "stroke", inherited[1])
            line_opacity = _svg_paint(attrs, "stroke-opacity", inherited[3])
            stroke_width = _svg_paint(attrs, "stroke-width", inherited[4])
            if (line_stroke != "none" and _svg_number(line_opacity) != 0
                    and _svg_number(stroke_width) != 0):
                if (_svg_number(values["x1"]), _svg_number(values["y1"])) != (
                    _svg_number(values["x2"]), _svg_number(values["y2"])
                ):
                    return True
        if tag in ("polyline", "polygon") and values["points"]:
            return True
        if tag in ("image", "use") and (values["href"] or values["xlink:href"]):
            return True
    for tag in ("text", "foreignObject"):
        matches = re.finditer(rf"<{tag}\b([^>]*)>(.*?)</{tag}\s*>", body, re.S | re.I)
        if any(not _svg_in_hidden_group(match.start(), hidden_groups)
               and _svg_visible(match.group(1), *inherited_style(match.start()))
               and _plain_html(match.group(2)) for match in matches):
            return True
    return False


def _js_without_comments(source: str) -> str:
    """Remove JS comments while preserving quoted strings for import checks."""
    out: list[str] = []
    index = 0
    quote = ""
    while index < len(source):
        char = source[index]
        if quote:
            out.append(char)
            if char == "\\" and index + 1 < len(source):
                index += 1
                out.append(source[index])
            elif char == quote:
                quote = ""
        elif char in "'\"`":
            quote = char
            out.append(char)
        elif source.startswith("//", index) or source.startswith("/*", index):
            line_comment = source.startswith("//", index)
            end = source.find("\n", index + 2) if line_comment else source.find("*/", index + 2)
            if end < 0:
                break
            if line_comment:
                out.append("\n")
                index = end
            else:
                out.extend("\n" if char == "\n" else " " for char in source[index:end + 2])
                index = end + 1
        else:
            out.append(char)
        index += 1
    return "".join(out)


def _js_executable_code(source: str) -> str:
    out: list[str] = []
    index = 0

    def blank(segment: str) -> str:
        return "".join("\n" if char == "\n" else " " for char in segment)

    def regex_can_start() -> bool:
        prefix = "".join(out).rstrip()
        after_control = bool(re.search(r"\b(?:if|while|for|with|catch)\s*\(.*\)\s*$", prefix))
        return (not prefix or prefix[-1] in "=(:,[!&|?{};" or prefix.endswith("=>") or after_control or
                bool(re.search(r"\b(?:return|case|throw|yield|await|typeof|void|delete|new|else|do)\s*$", prefix)))

    while index < len(source):
        char = source[index]
        if char in "'\"`":
            quote = char
            end = index + 1
            while end < len(source):
                if source[end] == "\\":
                    end += 2
                elif source[end] == quote:
                    end += 1
                    break
                else:
                    end += 1
            out.append(blank(source[index:end]))
            index = end
        elif source.startswith("//", index):
            end = source.find("\n", index + 2)
            end = len(source) if end < 0 else end
            out.append(blank(source[index:end]))
            index = end
        elif source.startswith("/*", index):
            close = source.find("*/", index + 2)
            end = len(source) if close < 0 else close + 2
            out.append(blank(source[index:end]))
            index = end
        elif char == "/" and regex_can_start():
            end = index + 1
            in_character_class = False
            while end < len(source):
                if source[end] == "\\":
                    end += 2
                elif source[end] == "[":
                    in_character_class = True
                    end += 1
                elif source[end] == "]":
                    in_character_class = False
                    end += 1
                elif source[end] == "/" and not in_character_class:
                    end += 1
                    while end < len(source) and source[end].isalpha():
                        end += 1
                    break
                else:
                    end += 1
            out.append(blank(source[index:end]))
            index = end
        else:
            out.append(char)
            index += 1
    return "".join(out)


def _pinned_mermaid_url(url: str) -> bool:
    return bool(re.search(r"mermaid", url, re.I) and re.search(
        r"(?:@|/v?|-v?)\d+\.\d+\.\d+(?:/|[?#]|$)|[?&]v=\d+\.\d+\.\d+", url, re.I
    ))


def has_pinned_mermaid_runtime(text: str) -> bool:
    active = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    pinned_library = False
    runtime_call = False
    for script in re.finditer(r"<script\b(?P<attrs>[^>]*)>(?P<body>.*?)</script\s*>", active, re.S | re.I):
        src = _html_attr(script.group("attrs"), "src")
        if _pinned_mermaid_url(src):
            pinned_library = True
        body_without_comments = _js_without_comments(script.group("body"))
        executable = _js_executable_code(body_without_comments)
        import_re = re.compile(
            r"\bimport\s*(?:\(\s*)?(?:(?:[\w$*{},\s]+?)\s+from\s+)?['\"]([^'\"]+)['\"]",
            re.S,
        )
        imports = [match.group(1) for match in import_re.finditer(body_without_comments)
                   if re.search(r"\bimport\b", executable[match.start():match.start() + 16])]
        if any(_pinned_mermaid_url(url) for url in imports):
            pinned_library = True
        code = executable
        run_call = re.search(r"\bmermaid\s*\.\s*run\s*\(\s*(?:\)|\{[^}]*\}\s*\))", code, re.S)
        custom_run_target = re.search(
            r"\bmermaid\s*\.\s*run\s*\(\s*\{[^}]*\b(?:querySelector|nodes)\s*:",
            body_without_comments,
            re.S,
        )
        initialize = re.search(r"\bmermaid\s*\.\s*initialize\s*\(", code)
        disabled_on_load = re.search(r"\bstartOnLoad\s*:\s*false\b", code, re.I)
        # Only the default .mermaid scan is safe as a page-wide exemption: a
        # custom selector could render one panel while leaving another raw.
        if (run_call and not custom_run_target) or (initialize and not disabled_on_load):
            runtime_call = True
    return pinned_library and runtime_call


def mermaid_html_contract(text: str) -> list[tuple[str, int, int, int, bool]]:
    """Return Mermaid contract counts per document/language panel."""
    active = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    runtime_renderer = has_pinned_mermaid_runtime(active)
    panels = []
    for article in re.finditer(r"<article\b(?P<attrs>[^>]*)>(?P<body>.*?)</article\s*>", active, re.S | re.I):
        doc = _html_attr(article.group("attrs"), "data-doc").lower()
        lang = _html_attr(article.group("attrs"), "data-lang").lower()
        if doc not in ("ts", "fsd") or lang not in ("th", "en"):
            continue
        diagram_count, labelled_count, runtime_sources = mermaid_source_stats(article.group("body"))
        svg_count = mermaid_static_svg_count(article.group("body"))
        panel_runtime = runtime_renderer and runtime_sources == diagram_count
        panels.append((f"{doc}/{lang}", diagram_count, labelled_count, svg_count, panel_runtime))
    return panels


def read_delivered(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        failures.append(f"delivered artifact is not valid UTF-8: {path.name} ({exc})")
        return ""


def check_common(text: str, label: str) -> None:
    leftovers = sorted(set(PLACEHOLDER_RE.findall(text)))
    check(not leftovers, f"{label} has unreplaced template placeholders: {leftovers[:6]}")
    # EV IDs belong in tables/registers. Markdown rows start with '|'/'-'/'*';
    # HTML rows/cells start with '<tr'/'<td'/'<th'. Lines inside code fences and
    # appendix/register sections are traceability surfaces, not narrative prose.
    inline_ev = [line.strip() for line in text.splitlines()
                 if EVIDENCE_RE.search(line)
                 and not line.lstrip().startswith(("|", "-", "*", "<tr", "<td", "<th", "<table"))]
    check(not inline_ev, f"{label} has EV tokens in narrative prose: {inline_ev[:3]}")
    for marker in MOJIBAKE_MARKERS:
        if marker in text:
            check(False, f"{label} contains mojibake {marker.encode('unicode_escape').decode('ascii')}")
    for phrase in ("not yet approved", "pending approval", "todo_apply", "approval_state"):
        check(phrase not in text.lower(), f"{label} embeds workflow approval state: {phrase}")


def shell_style_hash(text: str) -> str:
    match = re.search(r'<style id="shell-style">(.*?)</style>', text, re.S)
    return hashlib.sha256(match.group(1).encode("utf-8")).hexdigest() if match else ""


# --- canonical template ----------------------------------------------------
check(TEMPLATE.exists(), "canonical template missing")
template = TEMPLATE.read_text(encoding="utf-8") if TEMPLATE.exists() else ""

sections = [int(n) for n in re.findall(r"(?m)^## (\d+)\.", template)]
check(sections == list(range(1, 19)), f"template sections: expected 1..18, got {sections}")

appendices = re.findall(r"(?m)^## Appendix ([A-K])\.", template)
check(appendices == list("ABCDEFGHIJK"), f"template appendices: expected A..K, got {appendices}")

placeholders = set(re.findall(r"\{\{([A-Z_]+)\}\}", template))
required_ph = {
    "FULL_ROOT_OBJECT_NAME", "DOCUMENT_CONTROL", "OBJECT_IDENTIFICATION",
    "SOLUTION_BOUNDARY", "FINDINGS_RISKS", "FINAL_ACCEPTANCE_CLEANUP",
}
check(required_ph <= placeholders, f"template missing placeholders: {sorted(required_ph - placeholders)}")
check("EVIDENCE_STATUS_SUMMARY" in placeholders, "front-matter evidence status placeholder missing")
check("ARCHITECTURE_CLASSES" in placeholders, "front-matter architecture classes placeholder missing")
check("OVERALL_CONFIDENCE" in placeholders, "front-matter confidence placeholder missing")
check(template.count("```mermaid") % 2 == 0 or "```mermaid" not in template,
      "template has unbalanced mermaid fence")

# --- schema ----------------------------------------------------------------
check(SCHEMA.exists(), "evidence schema missing")
if SCHEMA.exists():
    try:
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        props = schema.get("properties", {})
        for key in ("evidence", "objects", "claims", "dependencies", "counts", "delivery"):
            check(key in props, f"schema missing property: {key}")
        check(schema.get("required", [])[:1] == ["schema_version"], "schema_version not required first")
    except json.JSONDecodeError as exc:
        failures.append(f"schema JSON invalid: {exc}")

# --- reference files named in the SKILL load map --------------------------
skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
for ref in sorted(set(re.findall(r"references/([a-z0-9-]+\.md)", skill))):
    check((ROOT / "references" / ref).exists(), f"load-map reference missing: {ref}")

# --- sample pair -----------------------------------------------------------
if not SAMPLE_MD.exists() or not SAMPLE_HTML.exists():
    # Fail, not skip: a missing canonical sample is a broken kit, and a note let ~40 checks
    # pass while examining nothing (observed 2026-12-07).
    failures.append("sample pair missing: " + str(SAMPLE_MD) + " / " + str(SAMPLE_HTML))
else:
    md = SAMPLE_MD.read_text(encoding="utf-8")
    html = SAMPLE_HTML.read_text(encoding="utf-8")

    md_sections = [int(n) for n in re.findall(r"(?m)^## (\d+)\.", md)]
    check(md_sections == list(range(1, 19)), f"sample MD sections: expected 1..18, got {md_sections}")
    check("### 3.1 Solution Boundary" in md, "sample MD missing section 3.1 Solution Boundary")
    check(bool(re.search(r"^\> \*\*Evidence status:\*\*", md, re.M)), "sample MD front-matter evidence status missing")
    check(bool(re.search(r"^\> \*\*Architecture classes:\*\*", md, re.M)), "sample MD front-matter architecture missing")
    check(bool(re.search(r"^\> \*\*Overall confidence:\*\*", md, re.M)), "sample MD front-matter confidence missing")
    check("SAMPLE" in md[:2000] and "MOCK" in md[:2000], "sample MD lacks a prominent SAMPLE/MOCK banner")

    # Four panels: TS/FSD × TH/EN, all inside one HTML file.
    panels = re.findall(r'<article class="[^"]*doc[^"]*"[^>]*data-doc="(ts|fsd)"[^>]*data-lang="(th|en)"[^>]*>', html)
    check(sorted(panels) == sorted([("ts", "th"), ("fsd", "th"), ("ts", "en"), ("fsd", "en")]),
          f"expected four panels (TS/FSD × TH/EN), got {panels}")

    for marker in ('id="exportWord"', 'id="print"',
                   'id="navToggle"', 'id="docs"', 'id="toc"', 'shell-js',
                   'data-sidebar="closed"', 'data-sidebar="open"', 'resetSidebar',
                   'search-hint', 'syncToc'):
        check(marker in html, f"sample HTML missing UI marker: {marker}")
    for stale in ('id="search"', 'id="searchScope"', 'clearMarks', 'scopeBtn',
                  'search.addEventListener'):
        check(stale not in html, f"sample HTML still contains removed search UI: {stale}")
    # Regression: short one-line sections (9/14/15) used to lose the active TOC
    # highlight to the next heading because the scroll-spy threshold was 140px.
    for token in ('pinnedId', 'getBoundingClientRect().top <= 80', 'clearPin',
                  'setTimeout(clearPin, 900)'):
        check(token in html, f"sample HTML lost TOC highlight fix: {token}")
    check('getBoundingClientRect().top <= 140' not in html,
          "sample HTML restored the 140px scroll-spy threshold (short-section bug)")
    check('layout.classList.toggle(\'sidebarClosed\')' not in html and "classList.toggle('open')" not in html,
          "sidebar still uses split desktop/mobile classes (stale-state bug)")
    check('max-width: 1080px' not in html and 'max-width: none' in html,
          "content card still re-centers when the sidebar toggles (shrink symptom)")
    check('class="scrim"' in html or 'class="scrim ' in html, "mobile drawer scrim missing")
    check('lang="th"' in html, "sample HTML lang is not th")
    check("SAMPLE" in html[:3000], "sample HTML lacks a prominent SAMPLE banner")
    # Whitespace-robust: the old html.replace(" ", "") missed a newline or tab between the
    # arguments (measured 2026-12-07: damaged code passed the old check, fails this regex).
    check(re.search(r"insertBefore\(\s*m\.firstChild\s*,\s*m\s*\)", html) is None,
          "search highlight code still contains the insertBefore(self) freeze pattern")
    check('aria-label="Export current document as a genuine .docx file"' in html,
          "export button label does not promise a genuine .docx")
    for token in ("text, headings and tables only", "no TOC field", "page numbers",
                  "images or brand styling"):
        check(token in html, f"export tooltip does not disclose its limits: {token}")

    # Derived Word rendition: real OOXML, no images, template geometry retained.
    check(SAMPLE_DOCX.exists(), "sample Word rendition missing")
    if SAMPLE_DOCX.exists():
        check(SAMPLE_DOCX.read_bytes()[:2] == b"PK", "sample Word rendition is not a .docx zip")
        import zipfile
        with zipfile.ZipFile(SAMPLE_DOCX) as zf:
            names = zf.namelist()
            check("word/document.xml" in names, "sample Word rendition lacks document.xml")
            check(not [n for n in names if n.startswith("word/media/")],
                  "sample Word rendition contains images/logos")
    for token in ('word/document.xml', '[Content_Types].xml', 'zipStore', 'crc32',
                  '.docx', 'Leelawadee UI'):
        check(token in html, f"HTML client-side docx writer missing token: {token}")
    check("application/msword" not in html, "HTML still contains the old .doc Blob export")

# --- DOCX exporter capability gate ----------------------------------------
check(EXPORT_DOCX.exists(), "tools/export_docx.py missing")
if EXPORT_DOCX.exists():
    exporter = EXPORT_DOCX.read_text(encoding="utf-8")
    check("DOCX_NOT_AVAILABLE" in exporter, "exporter does not report missing python-docx")
    check("pip install python-docx" in exporter, "exporter lacks install instruction")
    check("sys.exit(2)" in exporter, "exporter does not fail non-zero when capability absent")
    check(".docx" in exporter and "python-docx" in exporter, "exporter does not describe its real output")
    for token in ("--reference-doc", "reference.docx", "prepare_reference_document",
                  "REFERENCE_NOT_FOUND"):
        check(token in exporter, f"exporter does not reuse/handle the Word reference template: {token}")

    # FSD template follows the official functional-specification structure.
    for lang in ("th", "en"):
        m = re.search(r'data-doc="fsd"[^>]*data-lang="' + lang + r'"[^>]*>(.*?)</article>', html, re.S)
        check(m is not None, f"FSD {lang} panel body not found")
        if m:
            body = m.group(1)
            for token in ('Functional Overview', 'Functional Flow', 'Inputs, Outputs',
                          'Validation', 'Technical Realization', 'Test Scenarios',
                          'Findings and Open Questions', 'Evidence, Acceptance'):
                check(token.lower() in body.lower(), f"FSD {lang} panel missing section marker: {token}")
            check(bool(re.search(r'\bEV-\d{3}\b', body)), f"FSD {lang} panel has no evidence ID")

    # parity: evidence IDs in MD, HTML (all panels) and evidence-model.json
    md_ev = set(re.findall(r"\bEV-\d{3}\b", md))
    html_ev = set(re.findall(r"\bEV-\d{3}\b", html))
    check(bool(md_ev), "sample MD has no evidence IDs")
    check(md_ev <= html_ev, f"evidence IDs missing from HTML: {sorted(md_ev - html_ev)}")
    for lang in ("th", "en"):
        for doc in ("ts", "fsd"):
            m = re.search(r'data-doc="' + doc + r'"[^>]*data-lang="' + lang + r'"[^>]*>(.*?)</article>', html, re.S)
            if m:
                panel_ev = set(re.findall(r"\bEV-\d{3}\b", m.group(1)))
                check(panel_ev == md_ev, f"{doc}/{lang} panel evidence parity failed: {sorted(panel_ev ^ md_ev)}")

    md_obj = set(re.findall(r"\bZ[A-Z_]{4,}\b", md))
    html_obj = set(re.findall(r"\bZ[A-Z_]{4,}\b", html))
    only_md = {o for o in md_obj - html_obj if "MOCK" not in o}
    check(not only_md, f"canonical objects present only in MD: {sorted(only_md)[:8]}")

    # evidence-model.json sample
    check(SAMPLE_MODEL.exists(), "sample evidence-model.json missing")
    if SAMPLE_MODEL.exists():
        try:
            model = json.loads(SAMPLE_MODEL.read_text(encoding="utf-8"))
            check(model.get("schema_version") == "1.0.0", "sample model schema_version mismatch")
            model_ev = {e["id"] for e in model.get("evidence", [])}
            check(model_ev == md_ev, f"evidence-model IDs mismatch MD: {sorted(model_ev ^ md_ev)}")
            for key in ("solution", "architectures", "activated_modules", "evidence",
                        "objects", "claims", "dependencies", "counts", "delivery"):
                check(key in model, f"sample model missing key: {key}")
        except json.JSONDecodeError as exc:
            failures.append(f"sample evidence-model.json invalid: {exc}")

    # balanced tags for the static rendition
    for tag in ("table", "thead", "tbody", "tr", "th", "td", "div", "h2", "h3", "details", "svg", "article", "script"):
        opened = len(re.findall(rf"<{tag}[\s>]", html))
        closed = len(re.findall(rf"</{tag}>", html))
        check(opened == closed, f"sample HTML tag imbalance <{tag}>: {opened} open / {closed} close")

# --- Word design source ----------------------------------------------------
check(REFERENCE_DOCX.exists(), "central templates/word/reference.docx missing")
if REFERENCE_DOCX.exists():
    check(REFERENCE_DOCX.stat().st_size > 0, "central reference.docx is empty")
    check(REFERENCE_DOCX.read_bytes()[:2] == b"PK", "reference.docx is not a zip-based .docx")
    import zipfile
    with zipfile.ZipFile(REFERENCE_DOCX) as zf:
        images = [n for n in zf.namelist() if n.startswith("word/media/")]
        check(not images, f"reference.docx contains logos/images (remove them): {images}")
        names = zf.namelist()
        check("word/document.xml" in names and "word/styles.xml" in names,
              "reference.docx missing required OOXML parts")
    try:
        from docx import Document
        ref = Document(REFERENCE_DOCX)
        style_names = {s.name for s in ref.styles}
        for wanted in ("Normal2", "_Cover_Title", "1.1 Sub Header", "toc 1", "toc 2", "toc 3",
                       "Table Grid", "Normal Table"):
            check(wanted in style_names, f"reference.docx missing style: {wanted}")
        check(len(ref.tables) >= 3, "reference.docx lacks cover control/sign-off/data tables")
        check(len(ref.sections) >= 2, "reference.docx lacks separate cover/TOC and body sections")
        check(round(ref.sections[0].left_margin.cm, 2) == 1.27 and
              round(ref.sections[-1].left_margin.cm, 2) == 1.91,
              "reference.docx section margins do not match the project FS")
        from docx.enum.text import WD_ALIGN_PARAGRAPH
        from docx.oxml.ns import qn
        cover = [p for p in ref.paragraphs if p.style.name == "_Cover_Title"]
        check(len(cover) >= 3 and all(p.alignment == WD_ALIGN_PARAGRAPH.CENTER for p in cover),
              "reference.docx cover lines are not centered")
        widths = [round(c.width.cm, 2) for c in ref.tables[0].columns]
        check(widths == [1.44, 2.73, 5.33, 8.94],
              f"reference.docx Version Control widths wrong: {widths}")
        h2rpr = ref.styles["Heading 2"].element.find(qn("w:rPr"))
        color = h2rpr.find(qn("w:color")) if h2rpr is not None else None
        check(color is not None and str(color.get(qn("w:val"))).upper() == "00B0F0",
              "reference.docx Heading 2 lost the reference blue")
        check(all(s.footer.paragraphs[0].alignment == WD_ALIGN_PARAGRAPH.RIGHT for s in ref.sections),
              "reference.docx footer is not right-aligned")
    except ImportError:
        notes.append("python-docx not installed; deep reference.docx style checks skipped")
check(MAKE_REFERENCE.exists(), "tools/make_reference_docx.py missing")
packaging = (ROOT / "references" / "output-packaging.md").read_text(encoding="utf-8")
preflight = (ROOT / "references" / "compact-preflight.md").read_text(encoding="utf-8")
for token in ("templates/word/reference.docx", ".agents/word/brand.docx", "make_reference_docx.py",
              "export_docx.py", "--reference-doc"):
    check(token in packaging, f"output-packaging.md missing Word design token: {token}")
check(".agents/word/brand.docx" in preflight and "Q5b" in preflight,
      "preflight does not ask for the Word design source")

# --- cross-document consistency fixes --------------------------------------
skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
modules = (ROOT / "references" / "prd-and-architecture-modules.md").read_text(encoding="utf-8")
schema_text = SCHEMA.read_text(encoding="utf-8") if SCHEMA.exists() else ""
check(("`TS_ONLY` — **default**" in preflight or "`TS_ONLY` — **recommended default**" in preflight)
      and "`TS_FSD` — **default**" not in preflight,
      "FSD default conflict: TS_ONLY must be the recommended default, FSD opt-in")
check("per selected document" in skill and "each written artifact" in skill,
      "workflow does not produce/validate each selected document")
check("HTML" in schema_text and "`DOCX`, or `HTML`" in skill and "`HTML`" in packaging,
      "HTML format enum is inconsistent across schema, skill and packaging")
for doc_name, text in (("SKILL.md", skill), ("compact-preflight.md", preflight),
                       ("output-packaging.md", packaging)):
    check("WORD_COMPAT_DOC" not in text,
          f"{doc_name} still uses the retired WORD_COMPAT_DOC format")
check("validate_template_kit.py" in skill and "validate_template_kit.py" in packaging,
      "structural validator is not documented in skill/packaging")
check("RAP_SERVICE_UNVERIFIED" in modules and "serialize as `NOT_COLLECTED`" in modules,
      "FSD modules lack the architecture class or claim-class serialization rule")
claim_enum = re.search(r'"claim_class": \{[^}]+\}', schema_text, re.S)
check(claim_enum is not None and "UNRESOLVED" not in claim_enum.group(0),
      "schema claim_class still accepts UNRESOLVED as a class")
check("close reason" in (SAMPLE_MD.read_text(encoding="utf-8") if SAMPLE_MD.exists() else ""),
      "sample does not explain limitation close reasons")
# Prefer the repo-owned agent (the committed authority); fall back to the installed copy.
agent_file = ROOT / "agents" / "sap-abap-reverse-engineer-by-pongg.agent.md"
if not agent_file.exists():
    agent_file = Path.home() / ".copilot" / "agents" / "sap-abap-reverse-engineer-by-pongg.agent.md"
if agent_file.exists():
    agent_text = agent_file.read_text(encoding="utf-8")
    for token in ("FOCUSED", "CUSTOM", "COMPREHENSIVE", "MAXIMUM"):
        check(token in agent_text, f"agent lacks discovery-mode to intensity mapping: {token}")
    for token in ("JSONL in the OS temp directory", "do not use Markdown scratch files",
                  "SQLite", "derived-index-only plan", "never an authority for evidence"):
        check(token in agent_text, f"agent lacks scratchpad/storage policy: {token}")
    scalable = (ROOT / "references" / "scalable-analysis.md").read_text(encoding="utf-8")
    check("a Markdown scratch file would be an unparseable second authored copy" in scalable and
          "deferred, derived locator-index plan" in scalable,
          "scalable-analysis.md does not record the JSONL-over-Markdown/SQLite rationale")
else:
    if require_installed:
        failures.append(f"custom agent file not found under --installed: {agent_file}")
    else:
        notes.append("custom agent file not found; mode/intensity mapping check skipped (pass --installed to require it)")

# --- delivered artifacts ---------------------------------------------------
# Usage: python validate_template_kit.py [--delivered <path>] ...
# The legacy positional form is still accepted. This is the structural
# read-back replacement: it checks the delivered shell and content contract so
# a model need not re-emit whole artifacts merely to inspect them. It never
# judges analysis correctness or evidence genuineness, and it does not replace
# the browser click test or final acceptance.
delivered_paths: list[Path] = []
# Opt-in: on an installed machine the custom agent file must exist. Without the flag a
# missing agent stays a visible note, because the kit can be validated from a clone that
# has no installed agents at all.
require_installed = False
args = sys.argv[1:]
index = 0
while index < len(args):
    arg = args[index]
    if arg == "--delivered":
        index += 1
        if index >= len(args):
            failures.append("--delivered requires a path")
            break
        delivered_paths.append(Path(args[index]))
    elif arg == "--installed":
        require_installed = True
    elif not arg.startswith("--"):
        delivered_paths.append(Path(arg))
    index += 1

if delivered_paths:
    md_texts: dict[str, str] = {}
    html_texts: dict[str, str] = {}
    for delivered in delivered_paths:
        if not delivered.exists():
            failures.append(f"delivered artifact not found: {delivered}")
            continue
        label = delivered.name
        text = read_delivered(delivered)
        if not text:
            continue
        check_common(text, label)
        if delivered.suffix.lower() == ".md":
            md_texts[label] = text
            fences = text.count("```")
            check(fences % 2 == 0, f"{label} has unbalanced code fences: {fences}")
            blocks = re.findall(r"```mermaid\s*\n(.*?)```", text, re.S)
            for number, block in enumerate(blocks, 1):
                check(_mermaid_source(block),
                      f"{label} mermaid block {number} has no diagram type")
            notes.append(f"{label}: diagrams={len(blocks)}, evidence={len(set(EVIDENCE_RE.findall(text)))}")
        elif delivered.suffix.lower() == ".html":
            html_texts[label] = text
            panels = re.findall(
                r'<article class="[^"]*doc[^"]*"[^>]*data-doc="(ts|fsd)"[^>]*data-lang="(th|en)"[^>]*>',
                text)
            check(sorted(panels) == sorted([("ts", "th"), ("fsd", "th"), ("ts", "en"), ("fsd", "en")]),
                  f"{label} expected four panels, got {panels}")
            for token in ('<style id="shell-style">', 'id="shell-js"', 'id="langToggle"',
                          'id="navToggle"', 'id="theme"', 'id="exportWord"', 'id="print"',
                          'id="toc"', 'id="docs"', 'class="scrim"', 'id="shell-style"',
                          'sidePanel', 'setSidebar', 'resetSidebar'):
                check(token in text, f"{label} missing shell marker: {token}")
            for stale in ('id="search"', 'id="searchScope"', 'clearMarks', 'scopeBtn',
                          'search.addEventListener'):
                check(stale not in text, f"{label} contains removed search UI: {stale}")
            style_hash = shell_style_hash(text)
            canonical_hash = shell_style_hash(html) if SAMPLE_HTML.exists() else ""
            check(bool(style_hash) and style_hash == canonical_hash,
                  f"{label} shell-style block differs from the canonical sample")
            for doc in ("ts", "fsd"):
                for lang in ("th", "en"):
                    match = re.search(r'data-doc="' + doc + r'"[^>]*data-lang="' + lang +
                                      r'"[^>]*>(.*?)</article>', text, re.S)
                    check(match is not None and len(match.group(1).strip()) >= 200,
                          f"{label} panel {doc}/{lang} is missing or effectively empty")
            html_audit = inspect_delivered_html(text)
            delivered_ev = html_audit.registered
            check(bool(delivered_ev),
                  f"{label} has no evidence IDs in the evidence register/appendix")
            visible_ev = set(EVIDENCE_RE.findall("".join(html_audit.visible)))
            missing_ev = sorted(visible_ev - delivered_ev)
            check(not missing_ev, f"{label} visible evidence references are missing from the register: {missing_ev[:12]}")
            # Delivered FSD panels must follow the official eight-section
            # structure. The marker check above only covers the canonical
            # sample, so a delivered run could pass with the retired
            # PRD-era headings (Business Context / Capability Inventory / ...).
            fsd_markers = ('Functional Overview', 'Functional Flow', 'Inputs, Outputs',
                           'Validation', 'Technical Realization', 'Test Scenarios',
                           'Findings and Open Questions', 'Evidence, Acceptance')
            for lang in ("th", "en"):
                fsd_match = re.search(r'data-doc="fsd"[^>]*data-lang="' + lang +
                                      r'"[^>]*>(.*?)</article>', text, re.S)
                check(fsd_match is not None, f"{label} FSD {lang} panel not found")
                if fsd_match:
                    fsd_body = fsd_match.group(1)
                    headings = " ".join(html_audit.headings[lang]).lower()
                    missing = [m for m in fsd_markers if m.lower() not in headings]
                    check(not missing,
                          f"{label} FSD {lang} panel is missing official section markers: {missing}")
            # Thai text corrupted into '?' (PowerShell here-string / stdin pipe
            # re-encoding) is irreversible: the bytes are valid UTF-8 but the
            # prose is gone. The canonical sample has zero '?' in TH panels;
            # tolerate only a few punctuation marks, not hundreds.
            for lang in ("th",):
                for d in ("ts", "fsd"):
                    m = re.search(r'data-doc="' + d + r'"[^>]*data-lang="' + lang +
                                  r'"[^>]*>(.*?)</article>', text, re.S)
                    if m:
                        th_body = m.group(1)
                        qmarks = th_body.count("?")
                        thai_chars = len(re.findall(r"[\u0E00-\u0E7F]", th_body))
                        check(qmarks <= 10 or qmarks * 10 <= thai_chars,
                              f"{label} {d}/{lang} panel has {qmarks} '?' against "
                              f"{thai_chars} Thai chars — Thai prose was replaced by "
                              f"'?' (do not pipe Thai through a PowerShell here-string "
                              f"into Python stdin; write the file directly)")
            mermaid_panels = mermaid_html_contract(text)
            for panel, diagram_count, labelled_count, svg_count, runtime_renderer in mermaid_panels:
                check(labelled_count == diagram_count,
                      f"{label} {panel} Mermaid source diagrams are missing a labelled details block")
                rendered = svg_count == diagram_count or (
                    diagram_count > 0 and svg_count == 0 and runtime_renderer
                )
                check(rendered,
                      f"{label} {panel} Mermaid SVG count does not match diagrams and no pinned runtime renderer is present")
            by_panel = {panel: diagram_count for panel, diagram_count, *_ in mermaid_panels}
            for doc in ("ts", "fsd"):
                if f"{doc}/th" in by_panel and f"{doc}/en" in by_panel:
                    check(by_panel[f"{doc}/th"] == by_panel[f"{doc}/en"],
                          f"{label} {doc.upper()} Mermaid diagram counts differ between TH and EN panels")
            notes.append(f"{label}: panels={len(panels)}, evidence={len(delivered_ev)}")
        else:
            notes.append(f"{label}: unsupported suffix {delivered.suffix}; structural checks skipped")

    if md_texts and html_texts:
        md_ev: set[str] = set()
        for text in md_texts.values():
            md_ev |= set(EVIDENCE_RE.findall(text))
        for label, text in html_texts.items():
            html_ev = set(EVIDENCE_RE.findall(text))
            check(md_ev <= html_ev, f"{label} evidence parity failed: {sorted(md_ev - html_ev)[:8]}")

# --- report ----------------------------------------------------------------
if failures:
    print("FAIL")
    for item in failures:
        print(f"  - {item}")
    sys.exit(1)

print("PASS: template kit is structurally valid")
for item in notes:
    print(f"  note: {item}")
