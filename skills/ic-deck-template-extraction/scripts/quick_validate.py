#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Structured static validator for ic-deck-template-extraction (R23–R33, R50–R52).

Parses Markdown into a canonical template model, then validates Doc /
Slides outputs. Multi-source templates are inferred and validated as a combined content artifact. Fail-closed: zero checks, parse failure, or critical
rule violations → non-zero exit. Does NOT prove source fidelity or semantic
de-identification.

Runtime (deploy package needs only scripts/ + skill files):
  python scripts/quick_validate.py --template path/to/ic_deck_template.md
  python scripts/quick_validate.py --template FILE --mode slides
  python scripts/quick_validate.py --template FILE --entity-list path.txt

Development:
  python scripts/quick_validate.py --package
  python scripts/quick_validate.py --run-tests
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple

Result = Tuple[str, str, str]  # level, code, message

# ---------------------------------------------------------------------------
# Schemas
# ---------------------------------------------------------------------------

ANALYTICAL_SLIDE_FIELDS = [
    "slide_title_guidance",
    "recommended_position",
    "parent_section",
    "primary_message",
    "analytical_purpose",
    "required_content",
    "supporting_arguments",
    "evidence_requirements",
    "recommended_exhibit",
    "layout_guidance",
    "information_hierarchy",
    "transition_logic",
    "conditionality",
]

# Management pages may omit analytical fields via explained N/A.
MANAGEMENT_REQUIRED = [
    "recommended_position",
    "slide_title_guidance",
    "conditionality",
]
MANAGEMENT_NA_OK = [
    "parent_section",
    "primary_message",
    "analytical_purpose",
    "required_content",
    "supporting_arguments",
    "evidence_requirements",
    "recommended_exhibit",
    "layout_guidance",
    "information_hierarchy",
    "transition_logic",
]

DOC_SECTION_MARKERS = {
    "purpose": [
        "purpose",
        "用途",
        "目的",
    ],
    "key_questions": [
        "key_questions",
        "key questions",
        "关键问题",
        "问题",
    ],
    "required_content": [
        "required_content",
        "required content",
        "所需内容",
        "内容",
        "所需信息",
    ],
    "analysis": [
        "recommended_analysis",
        "analysis",
        "分析",
        "分析方法",
        "分析要求",
        "建议分析",
    ],
    "evidence": [
        "evidence_requirements",
        "evidence",
        "证据",
        "证据要求",
    ],
    "expected_judgment": [
        "expected_conclusion",
        "expected_judgment",
        "预期结论",
        "预期判断",
        "判断类型",
    ],
}

FIELD_ALIASES = {
    "position": "recommended_position",
    "position_parent": "recommended_position",
    "parent": "parent_section",
    "parent_section_parent_subsection": "parent_section",
    "title_guidance": "slide_title_guidance",
    "slide_title": "slide_title_guidance",
    "evidence": "evidence_requirements",
    "exhibit": "recommended_exhibit",
    "layout": "layout_guidance",
    "hierarchy": "information_hierarchy",
    "transition": "transition_logic",
    "适用性": "conditionality",
    "主消息": "primary_message",
    "分析用途": "analytical_purpose",
    "所需内容": "required_content",
    "支持论据": "supporting_arguments",
    "证据要求": "evidence_requirements",
    "推荐图表": "recommended_exhibit",
    "布局指导": "layout_guidance",
    "信息层级": "information_hierarchy",
    "过渡逻辑": "transition_logic",
    "标题指导": "slide_title_guidance",
}

LEAK_PATTERNS = [
    (r"\bobserved_slide_count\s*[:=]\s*\d+", "LEAK_META"),
    (r"\bsource_slide_number\b", "LEAK_META"),
    (r"\breview_required\s*=", "LEAK_META"),
    (r"\bmapped from\b", "LEAK_META"),
    (r"\bSYNTHETIC-[A-Z0-9]+\b", "LEAK_META"),
    (r"原第\s*\d+\s*页", "LEAK_META"),
    (r"observed\s*=\s*\d+", "LEAK_META"),
    (r"source[-_ ]observation", "LEAK_META"),
    (r"\bsource_coverage\b", "LEAK_META"),
    (r"\bpdf_page_number\b", "LEAK_META"),
    (r"display_order\s*[:=]\s*\d+", "LEAK_META"),
    (r"observed\s+page\s*count\s*[:=]", "LEAK_META"),
    (r"page-count table", "LEAK_META"),
    (r"观察页数\s*[（(]\s*来源\s*[）)]\s*[:：]?\s*\d*", "LEAK_META"),
    (r"(?<![无禁不未])观察页数\s*[:：=]\s*\d+", "LEAK_META"),
    (r"Observed\s+Source\s+Slide\s+Count\s*[:=]\s*\d+", "LEAK_META"),
    (r"来源文件\s*路径\s*[:：]", "LEAK_META"),
    (r"source\s+file\s+path\s*[:=]", "LEAK_META"),
    (r"内部审计标记\s*[:：]", "LEAK_META"),
    (r"source\s+location\s*[:=]", "LEAK_META"),
]
# Meta tokens that look like exhibit IDs but are documentation placeholders.
EXHIBIT_META_TOKENS = {"EX-ID", "EX-IDS", "EX-XXX", "EX-FOO"}

SLIDE_HEADING_RE = re.compile(
    r"^(#{2,4})\s+((?:S|B|A)\d+)\b(?:\s*[—–\-:]\s*(.+))?$",
    re.M,
)
FIELD_LINE_RE = re.compile(
    r"^\s*[-*]?\s*\*\*([^*]+?)\*\*\s*[:：]?\s*(.*)$"
    r"|^\s*[-*]\s*([A-Za-z_\u4e00-\u9fff][\w\s/\-\u4e00-\u9fff]*)\s*[:：]\s*(.*)$"
    r"|^\s*([A-Za-z_][\w]*)\s*[:：]\s*(.*)$",
    re.M,
)
EXHIBIT_ID_RE = re.compile(r"\bEX-[A-Z0-9]+(?:-[A-Z0-9]+)*\b")
SLIDE_ID_REF_RE = re.compile(r"\b(?:S|B|A)\d+\b")
SEC_ID_RE = re.compile(r"\b(?:SEC|SUB)-[A-Z0-9-]+\b")
BASELINE_IDS_RE = re.compile(
    r"baseline_slide_ids\**?\s*[:：]\s*([^\n]+)",
    re.I,
)
TOTAL_BASELINE_RE = re.compile(
    r"(?:Total baseline|total_baseline|基准总数|基准页数)\**?\s*[:：]\s*"
    r"(?:(\d+)\s*core(?:\s+analytical)?\s+slides?|(\d+))",
    re.I,
)
SECTION_SUBTOTAL_RE = re.compile(
    r"(?:章节小计|section\s+subtotal|父级推荐|Business quality|Risk and validation)"
    r"[^\n]{0,40}?(?:[=：:]\s*|=?\s*)(\d{1,4})\s*(?:页|slides?)?",
    re.I,
)
BACKUP_RANGE_RE = re.compile(
    r"(?:backup|备用)[^\n]{0,40}?(\d+)\s*[–\-~至到]\s*(\d+)",
    re.I,
)
APPENDIX_RANGE_RE = re.compile(
    r"(?:appendix|附录)[^\n]{0,40}?(\d+)\s*[–\-~至到]\s*(\d+)",
    re.I,
)
SUPPORT_RANGE_RE = re.compile(
    r"(?:support slides?|支持页)[^\n]{0,20}?(\d+)\s*[–\-~至到]\s*(\d+)",
    re.I,
)
MODE_DECLARE_RE = re.compile(
    r"(?:template_mode|primary_template_mode|输出模式|模式)\s*[:：]\s*"
    r"\*?\*?(doc|slides|document|slide|文档|演示|幻灯片)\*?\*?",
    re.I,
)
MULTI_MODE_DECLARE_RE = re.compile(
    r"(?:template_modes|input_modes)\s*[:：=]\s*\[[^\]]*\b(?:doc|document)\b[^\]]*\b(?:slides|slide)\b[^\]]*\]"
    r"|(?:template_modes|input_modes)\s*[:：=]\s*\[[^\]]*\b(?:slides|slide)\b[^\]]*\b(?:doc|document)\b[^\]]*\]",
    re.I,
)
LANG_DECLARE_RE = re.compile(
    r"(?:output_language|输出语言|语言)\s*[:：]\s*([^\n]+)",
    re.I,
)
CONDITIONALITY_OK = re.compile(
    r"\b(required|recommended|conditional)\b|必需|推荐|条件",
    re.I,
)
MAX_REASONABLE_OPTIONAL_RANGE = 20


# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------


@dataclass
class SlideSpec:
    slide_id: str
    heading_title: str
    role: str  # analytical | management | backup | appendix
    fields: Dict[str, str] = field(default_factory=dict)
    field_counts: Dict[str, int] = field(default_factory=dict)
    start: int = 0


@dataclass
class SectionSpec:
    heading: str
    level: int
    section_id: Optional[str]
    role: str  # analytical | management | appendix
    body: str
    markers_found: Set[str] = field(default_factory=set)


@dataclass
class BudgetBlock:
    baseline_ids: List[str] = field(default_factory=list)
    stated_total: Optional[int] = None
    adds: List[str] = field(default_factory=list)
    removes: List[str] = field(default_factory=list)
    merges: List[str] = field(default_factory=list)
    raw_text: str = ""


@dataclass
class ParsedTemplate:
    path: Path
    text: str
    mode: str
    declared_mode: Optional[str] = None
    declared_language: Optional[str] = None
    slides: List[SlideSpec] = field(default_factory=list)
    sections: List[SectionSpec] = field(default_factory=list)
    exhibits: Set[str] = field(default_factory=set)
    budget: BudgetBlock = field(default_factory=BudgetBlock)
    parse_errors: List[Result] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def skill_root(explicit: Path | None) -> Path:
    if explicit is not None:
        return explicit.resolve()
    return Path(__file__).resolve().parent.parent


def normalize_key(raw: str) -> str:
    key = raw.strip().lower().replace("：", ":").rstrip(":：").strip()
    key = re.sub(r"[\s/\-]+", "_", key)
    key = re.sub(r"_+", "_", key).strip("_")
    if key in FIELD_ALIASES:
        return FIELD_ALIASES[key]
    if key.startswith("parent_section"):
        return "parent_section"
    return key


def is_explained_na(value: str) -> bool:
    text = value.strip()
    if not re.match(r"^n/?a\b", text, flags=re.I):
        return False
    if re.match(r"^n/?a\s*[\(（]", text, flags=re.I):
        inner = re.sub(r"^n/?a\s*[\(（]\s*", "", text, flags=re.I)
        inner = re.sub(r"[\)）]\s*$", "", inner).strip()
        return len(inner) >= 2
    rest = re.sub(r"^n/?a\b\s*[—–\-:：,]?\s*", "", text, flags=re.I).strip()
    return len(rest) >= 2


def is_bare_na(value: str) -> bool:
    return bool(re.match(r"^n/?a\s*$", value.strip(), flags=re.I))


def classify_slide_role(slide_id: str, title: str, fields: Dict[str, str]) -> str:
    blob = f"{slide_id} {title} {fields.get('conditionality', '')} {fields.get('slide_title_guidance', '')}".lower()
    if slide_id.startswith("B"):
        return "backup"
    if slide_id.startswith("A"):
        return "appendix"
    if re.search(r"cover|封面|agenda|目录|divider|分隔|back\s*cover|封底|管理性", blob):
        return "management"
    if re.search(r"n/?a\s*[\(（].*管理", fields.get("primary_message", ""), re.I):
        return "management"
    return "analytical"


def classify_section_role(heading: str, section_id: Optional[str]) -> str:
    h = heading.lower()
    if re.search(r"附录|appendix|附件|checklist|保密|封面|目录", h):
        return "appendix" if re.search(r"附录|appendix|附件", h) else "management"
    if section_id and section_id.startswith("SEC-APP"):
        return "appendix"
    return "analytical"


# ---------------------------------------------------------------------------
# Parser (R23)
# ---------------------------------------------------------------------------


def parse_slide_specs(text: str) -> List[SlideSpec]:
    matches = list(SLIDE_HEADING_RE.finditer(text))
    specs: List[SlideSpec] = []
    for i, match in enumerate(matches):
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        section_break = re.search(r"^##\s+(?!#)", text[start:end], flags=re.M)
        body = text[start : start + section_break.start()] if section_break else text[start:end]
        slide_id = match.group(2)
        title = (match.group(3) or "").strip()
        fields: Dict[str, str] = {"slide_id": slide_id}
        counts: Dict[str, int] = {}
        for line in body.splitlines():
            m = FIELD_LINE_RE.match(line)
            if not m:
                continue
            if m.group(1) is not None:
                raw_key, raw_val = m.group(1), m.group(2)
            elif m.group(3) is not None:
                raw_key, raw_val = m.group(3), m.group(4)
            else:
                raw_key, raw_val = m.group(5), m.group(6)
            key = normalize_key(raw_key)
            counts[key] = counts.get(key, 0) + 1
            if key == "parent_section" and "/" in (raw_val or ""):
                parts = [p.strip() for p in raw_val.split("/", 1)]
                fields["parent_section"] = parts[0]
                if len(parts) > 1:
                    fields.setdefault("parent_subsection", parts[1])
                continue
            fields[key] = (raw_val or "").strip()
        role = classify_slide_role(slide_id, title, fields)
        specs.append(
            SlideSpec(
                slide_id=slide_id,
                heading_title=title,
                role=role,
                fields=fields,
                field_counts=counts,
                start=match.start(),
            )
        )
    return specs


def defined_exhibits(text: str) -> Set[str]:
    defined: Set[str] = set()
    for line in text.splitlines():
        stripped = line.strip()
        if re.match(r"#{2,4}\s+", stripped) and "EX-" in stripped:
            defined.update(EXHIBIT_ID_RE.findall(stripped))
            continue
        for match in re.finditer(
            r"\*\*(EX-[A-Z0-9-]+)\s*[:：]?\*\*|\*\*(EX-[A-Z0-9-]+)\*\*",
            stripped,
        ):
            defined.update(g for g in match.groups() if g)
        plain = re.match(r"(EX-[A-Z0-9-]+)\s*[:：]", stripped)
        if plain:
            defined.add(plain.group(1))
    return defined


def parse_budget(text: str) -> BudgetBlock:
    budget = BudgetBlock(raw_text=text)
    m = BASELINE_IDS_RE.search(text)
    if m:
        budget.baseline_ids = re.findall(r"\b[SBA]\d+\b", m.group(1))
    tm = TOTAL_BASELINE_RE.search(text)
    if tm:
        budget.stated_total = int(tm.group(1) or tm.group(2))
    # Adjustments
    for add_m in re.finditer(r"\bAdd\s+((?:B|A|S)\d+)\b", text, re.I):
        budget.adds.append(add_m.group(1))
    for rem_m in re.finditer(r"\bRemove\s+((?:B|A|S)\d+)\b", text, re.I):
        budget.removes.append(rem_m.group(1))
    for mer_m in re.finditer(
        r"\bMerge\s+((?:S|B|A)\d+)\s*\+\s*((?:S|B|A)\d+)",
        text,
        re.I,
    ):
        budget.merges.append(f"{mer_m.group(1)}+{mer_m.group(2)}")
    return budget


def parse_document_sections(text: str) -> List[SectionSpec]:
    """Parse ## / ### blocks that look like section specifications."""
    # Prefer region after architecture / before exhibits or writing.
    heading_re = re.compile(r"^(#{2,3})\s+(.+?)\s*$", re.M)
    matches = list(heading_re.finditer(text))
    sections: List[SectionSpec] = []
    skip_titles = re.compile(
        r"^(用途|架构|标题树|写作|检查|清单|章节规范|跨章节|一致性|适用范围|适用性|"
        r"Applicability|品牌中性|Branding\s+Neutrality|下游 IC Deck 的品牌资产使用|Downstream Brand Asset Usage|模板层面的品牌中性|Template-level Branding Neutrality|准确性与使用权限|Accuracy,? Context and Usage Rights|Accuracy and Usage Permissions|图表\s*schema|reusable|purpose and use|architecture|"
        r"writing|consistency|slide-by-slide|slide architecture|slides architecture|slide plan|建议页|模板用途|最终写作|输出清洁)",
        re.I,
    )
    for i, match in enumerate(matches):
        level = len(match.group(1))
        heading = match.group(2).strip()
        if skip_titles.search(heading):
            continue
        # Skip pure slide headings and exhibit schema headings
        if SLIDE_HEADING_RE.match(match.group(0)):
            continue
        if EXHIBIT_ID_RE.search(heading) or heading.startswith("EX-"):
            continue
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        body = text[start:end].strip()
        sid_m = SEC_ID_RE.search(heading) or SEC_ID_RE.search(body[:200])
        section_id = sid_m.group(0) if sid_m else None
        role = classify_section_role(heading, section_id)
        markers: Set[str] = set()
        body_l = body.lower()
        for name, aliases in DOC_SECTION_MARKERS.items():
            for alias in aliases:
                if alias.lower() in body_l or f"**{alias}" in body.lower():
                    markers.add(name)
                    break
        sections.append(
            SectionSpec(
                heading=heading,
                level=level,
                section_id=section_id,
                role=role,
                body=body,
                markers_found=markers,
            )
        )
    return sections


def detect_mode(text: str, slides: List[SlideSpec], forced: Optional[str] = None) -> Tuple[str, Optional[str]]:
    """Detect the two public modes; `multi_source` is an internal validation state, not a public extraction mode."""
    if forced in {"doc", "slides"}:
        return ("document" if forced == "doc" else "slide"), ("document" if forced == "doc" else "slide")

    declared = None
    if MULTI_MODE_DECLARE_RE.search(text):
        declared = "multi_source"
    else:
        dm = MODE_DECLARE_RE.search(text)
        if dm:
            raw = dm.group(1).lower()
            if raw in {"doc", "document", "文档"}:
                declared = "document"
            elif raw in {"slides", "slide", "演示", "幻灯片"}:
                declared = "slide"

    has_slides = bool(slides)
    has_budget = bool(BASELINE_IDS_RE.search(text) or TOTAL_BASELINE_RE.search(text))
    has_slide_plan = bool(
        re.search(r"slide-by-slide|逐页(?:计划|规范|起草)|baseline_slide_ids", text, re.I)
    )
    # A real document hierarchy is signaled by section-ID headings, not by
    # SEC-* references inside slide records (e.g. parent_section fields).
    has_doc_tree = bool(
        re.search(r"Doc\s*mode|Document\s*mode|报告形态|投资建议书形态|Word/PDF\s*报告", text, re.I)
        or re.search(r"^#{1,4}\s+.*\bSEC-[A-Z0-9-]+\b", text, re.M)
    )

    if declared:
        return declared, declared

    if has_slides or has_budget or has_slide_plan:
        structural = "multi_source" if has_doc_tree and has_slides else "slide"
    elif has_doc_tree or (bool(re.search(r"^#{2,3}\s+", text, re.M)) and not has_slides):
        structural = "document"
    else:
        structural = "document"
    return structural, None


def parse_template(path: Path, *, mode: Optional[str] = None) -> ParsedTemplate:
    errors: List[Result] = []
    if not path.exists():
        errors.append(("CRITICAL", "PARSE_IO", f"Template not found: {path}"))
        return ParsedTemplate(path=path, text="", mode="document", parse_errors=errors)
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        errors.append(("CRITICAL", "PARSE_IO", f"Cannot read {path}: {exc}"))
        return ParsedTemplate(path=path, text="", mode="document", parse_errors=errors)
    if not text.strip():
        errors.append(("CRITICAL", "PARSE_EMPTY", f"Empty template: {path}"))
        return ParsedTemplate(path=path, text=text, mode="document", parse_errors=errors)

    fences = re.findall(r"^```", text, flags=re.M)
    if len(fences) % 2 != 0:
        errors.append(("CRITICAL", "MD_FENCE", f"Unbalanced fences: {path}"))

    slides = parse_slide_specs(text)
    detected, declared = detect_mode(text, slides, forced=mode)
    budget = parse_budget(text)
    exhibits = defined_exhibits(text)
    sections = parse_document_sections(text) if detected in {"document", "multi_source"} else []

    lang = None
    lm = LANG_DECLARE_RE.search(text)
    if lm:
        lang = lm.group(1).strip()

    return ParsedTemplate(
        path=path,
        text=text,
        mode=detected,
        declared_mode=declared,
        declared_language=lang,
        slides=slides,
        sections=sections,
        exhibits=exhibits,
        budget=budget,
        parse_errors=errors,
    )


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


def _heading_block(text: str, heading_pattern: str) -> str:
    """Return a Markdown heading block, stopping at the next same/higher heading."""
    match = re.search(heading_pattern, text, flags=re.I | re.M)
    if not match:
        return ""
    level = len(match.group(1))
    rest = text[match.end():]
    next_heading = re.search(rf"^#{{1,{level}}}\s+", rest, flags=re.M)
    return rest[: next_heading.start()] if next_heading else rest


def check_branding_policy(text: str, path: Path, results: List[Result]) -> None:
    """R50–R52: require source-neutral template policy + downstream brand permission."""
    heading = r"^(#{1,3})\s+.*(?:品牌中性与下游品牌资产使用|Branding Neutrality\s*(?:&|and)\s*Downstream Brand Asset Use).*$"
    block = _heading_block(text, heading)
    if not block:
        results.append(("CRITICAL", "BRAND_POLICY_MISSING", f"Missing Branding Neutrality & Downstream Brand Asset Use section in {path}"))
        return

    source_block = _heading_block(block, r"^(#{2,4})\s+.*(?:模板层面的品牌中性|Template-level Branding Neutrality).*$")
    downstream_block = _heading_block(block, r"^(#{2,4})\s+.*(?:下游 IC Deck 的品牌资产使用|Downstream Brand Asset Usage).*$")
    accuracy_block = _heading_block(block, r"^(#{2,4})\s+.*(?:准确性与使用权限|Accuracy,? Context and Usage Rights|Accuracy and Usage Permissions).*$")

    if not source_block or not re.search(r"来源|source", source_block, re.I) or not re.search(r"logo|brand|品牌|标识", source_block, re.I) or not re.search(r"不得|不复制|不保留|不要|移除|do not|must not|must not carry|must be removed", source_block, re.I):
        results.append(("CRITICAL", "BRAND_SOURCE_NEUTRALITY", f"Branding policy does not clearly prohibit carrying source branding into the template in {path}"))

    if not downstream_block:
        results.append(("CRITICAL", "BRAND_DOWNSTREAM_PERMISSION", f"Missing downstream brand-asset usage subsection in {path}"))
    else:
        has_target = bool(re.search(r"目标|target|ecosystem|客户|合作伙伴|供应商|竞争者", downstream_block, re.I))
        has_asset = bool(re.search(r"logo|brand|品牌|标识|图片|image", downstream_block, re.I))
        has_permission = bool(re.search(r"允许|可以|可使用|may use|may be used|permitted|can use|allow", downstream_block, re.I))
        if not (has_target and has_asset and has_permission):
            results.append(("CRITICAL", "BRAND_DOWNSTREAM_PERMISSION", f"Downstream section must explicitly permit relevant target / ecosystem brand assets in {path}"))

        blanket_patterns = [
            r"(?:最终|下游|新生成的?)\s*(?:IC\s*Deck|deck|演示文稿|投资建议书|报告)[^\n]{0,100}(?:不得|禁止|不允许|不可|严禁|must\s+not|must\s+never|prohibited)[^\n]{0,80}(?:任何|所有|any|all)?\s*(?:logo|brand|品牌|标识)",
            r"(?:不得|禁止|不允许|不可|严禁|must\s+not|must\s+never|prohibited)[^\n]{0,45}(?:任何|所有|any|all)\s*(?:logo|brand|品牌|标识)",
        ]
        for pat in blanket_patterns:
            if re.search(pat, downstream_block, re.I):
                results.append(("CRITICAL", "BRAND_DOWNSTREAM_BAN", f"Blanket downstream no-logo/no-brand restriction detected in {path}"))
                break

    if not accuracy_block or not re.search(r"logo|brand|品牌|标识", accuracy_block, re.I) or not re.search(r"证据|关系|endorsement|permission|权限|准确", accuracy_block, re.I):
        results.append(("WARNING", "BRAND_ACCURACY_GUIDANCE", f"Branding policy should explain evidence / relationship accuracy and usage permissions in {path}"))

    source_asset_patterns = [
        r"!\[[^\]]*(?:source|reference|原案例|来源)[^\]]*(?:logo|brand|品牌|标识)[^\]]*\]\([^)]+\)",
        r"(?:source|reference|原案例|来源)(?:\s+company|\s+project|公司|项目)?\s*(?:logo|brand|品牌|标识)\s*[:：=]\s*\S+\.(?:png|jpe?g|svg|webp)",
    ]
    for pat in source_asset_patterns:
        if re.search(pat, text, re.I):
            results.append(("CRITICAL", "BRAND_SOURCE_ASSET", f"Explicit source-brand image / asset reference remains in template {path}"))
            break


def check_applicability_envelope(text: str, path: Path, results: List[Result]) -> None:
    """R39: structural Applicability Envelope presence and anti-patterns."""
    has_core = bool(
        re.search(r"\bcore[_-]?fit\b|核心适用|直接适用", text, re.I)
    )
    has_adapt = bool(
        re.search(r"\badapt[_-]?fit\b|有条件适用|条件适用", text, re.I)
    )
    has_oos = bool(
        re.search(r"\bout[_-]?of[_-]?scope\b|不宜直接适用|不适用边界|不适用", text, re.I)
    )
    has_envelope_header = bool(
        re.search(
            r"applicability_envelope|适用范围|适用性契约|Applicability Envelope",
            text,
            re.I,
        )
    )
    if not (has_envelope_header or (has_core and has_adapt and has_oos)):
        results.append(
            (
                "CRITICAL",
                "APPL_MISSING",
                f"Missing Template Applicability Envelope "
                f"(need scope section with core/adapt/out-of-scope) in {path}",
            )
        )
        return
    if not has_core:
        results.append(
            ("CRITICAL", "APPL_CORE", f"Missing Core-fit / 核心适用 declaration in {path}")
        )
    if not has_adapt:
        results.append(
            ("CRITICAL", "APPL_ADAPT", f"Missing Adapt-fit / 有条件适用 declaration in {path}")
        )
    if not has_oos:
        results.append(
            (
                "CRITICAL",
                "APPL_OOS",
                f"Missing Out-of-scope / 不宜直接适用 boundary in {path}",
            )
        )

    dim_hits = 0
    dim_patterns = [
        r"decision_type|投资决策类型|投决",
        r"argument_chain|核心论证链|论证链",
        r"stage_profile|企业发展阶段|发展阶段|融资阶段",
        r"evidence_mechanisms|证据机制|商业化与证据|收入确认",
        r"institutional|机构及交易|交易约束|治理约束",
    ]
    for pat in dim_patterns:
        if re.search(pat, text, re.I):
            dim_hits += 1
    if dim_hits < 2:
        results.append(
            (
                "CRITICAL",
                "APPL_DIMS",
                f"Applicability Envelope lacks multi-dimension basis "
                f"(need ≥2 of decision/argument/stage/evidence/institutional) in {path}",
            )
        )

    # Industry-label-only narrowing without argument chain
    industry_only = bool(
        re.search(
            r"(?:适用于|适用行业|applicable\s+to)\s*[^。\n]{0,40}"
            r"(半导体|硬科技|生物医药|新能源|消费|SaaS|industry)",
            text,
            re.I,
        )
    )
    has_chain = bool(re.search(r"argument_chain|核心论证链|论证链", text, re.I))
    if industry_only and not has_chain:
        results.append(
            (
                "CRITICAL",
                "APPL_INDUSTRY_ONLY",
                f"Scope appears industry-label-only without argument-chain basis in {path}",
            )
        )

    # Over-broad claims (industry-universal) are structural defects even if
    # an adapt_fit label exists — require explicit non-empty out-of-scope
    # that is not a mere「无」.
    if re.search(
        r"适用于\s*所有|适用全部|all\s+industries|所有硬科技|universal\s+IC|"
        r"适用于\s*任何\s*(股权|投资)|core_fit\s*[:：].{0,20}所有硬科技",
        text,
        re.I,
    ):
        oos_line = None
        for ln in text.splitlines():
            if re.search(r"out_of_scope|不宜直接适用|不适用边界", ln, re.I):
                oos_line = ln
                break
        weak_oos = (not oos_line) or re.search(
            r"[:：]\s*(无|none|n/?a)\s*$", oos_line.strip(), re.I
        )
        if weak_oos:
            results.append(
                (
                    "CRITICAL",
                    "APPL_OVERBROAD",
                    f"Unsupported universal applicability claim without "
                    f"substantive out-of-scope boundary in {path}",
                )
            )

    # Legacy mutually-exclusive misuse hint (warning): source-observed as sole class
    if re.search(r"applicability_class\s*[:：]\s*source-observed", text, re.I):
        results.append(
            (
                "WARNING",
                "APPL_LEGACY",
                f"Legacy applicability_class=source-observed; "
                f"prefer origin_status + orthogonal class in {path}",
            )
        )


def check_leakage(text: str, path: Path, results: List[Result], entity_list: Optional[Path]) -> None:
    for pattern, code in LEAK_PATTERNS:
        for m in re.finditer(pattern, text, flags=re.I):
            # Ignore checklist lines that prohibit the metadata (无/禁止/不得…).
            line_start = text.rfind("\n", 0, m.start()) + 1
            line_end = text.find("\n", m.end())
            line = text[line_start : line_end if line_end != -1 else len(text)]
            if re.search(r"无观察页数|不得|禁止|勿|不要.*(观察页数|source_slide|mapped from)", line):
                continue
            results.append(
                ("CRITICAL", code, f"Prohibited metadata/pattern {pattern!r} in {path}")
            )
            break
    if re.search(
        r"\|\s*(source|src|来源)\s*(page|slide|id|页)\s*\|[^\n]*\|\s*(observed|status|mapped|观察)",
        text,
        flags=re.I,
    ):
        results.append(("CRITICAL", "LEAK_TABLE", f"Source-observation style table in {path}"))

    if entity_list and entity_list.exists():
        try:
            entities = [
                ln.strip()
                for ln in entity_list.read_text(encoding="utf-8").splitlines()
                if ln.strip() and not ln.strip().startswith("#")
            ]
        except OSError as exc:
            results.append(("CRITICAL", "ENTITY_IO", f"Cannot read entity list: {exc}"))
            entities = []
        for ent in entities:
            if len(ent) < 2:
                continue
            if ent in text:
                # Locate first line
                line_no = next(
                    (i + 1 for i, ln in enumerate(text.splitlines()) if ent in ln),
                    0,
                )
                results.append(
                    (
                        "CRITICAL",
                        "LEAK_ENTITY",
                        f"Entity {ent!r} found at line {line_no} in {path}",
                    )
                )


def check_slide_records(model: ParsedTemplate, results: List[Result]) -> None:
    path = model.path
    if model.mode in {"slide", "multi_source"} and not model.slides:
        results.append(
            (
                "CRITICAL",
                "SLIDE_MISSING",
                f"No slide specifications found (expected ### S1 / B1 / A1) in {path}",
            )
        )
        return

    seen: Set[str] = set()
    for spec in model.slides:
        sid = spec.slide_id
        if sid in seen:
            results.append(("CRITICAL", "SLIDE_DUP", f"Duplicate slide_id {sid} in {path}"))
        seen.add(sid)

        for key, count in spec.field_counts.items():
            if count > 1 and key in ANALYTICAL_SLIDE_FIELDS:
                results.append(
                    (
                        "CRITICAL",
                        "SLIDE_DUP_FIELD",
                        f"{sid}: duplicate field {key} ({count}x) in {path}",
                    )
                )

        if spec.role == "management":
            required = MANAGEMENT_REQUIRED
            # parent_section may be N/A with reason
            for req in required:
                val = spec.fields.get(req, "")
                if not val.strip():
                    results.append(
                        (
                            "CRITICAL",
                            "SLIDE_FIELD",
                            f"{sid}: missing required field {req} (management) in {path}",
                        )
                    )
            for req in MANAGEMENT_NA_OK:
                val = spec.fields.get(req, "")
                if not val.strip():
                    # Allow omission on management pages only if not present —
                    # prefer explained N/A when present.
                    continue
                if is_bare_na(val) or (
                    re.match(r"^n/?a\b", val, re.I) and not is_explained_na(val)
                ):
                    results.append(
                        (
                            "CRITICAL",
                            "SLIDE_NA",
                            f"{sid}: {req} unexplained N/A in {path}",
                        )
                    )
            continue

        # Analytical / backup / appendix analysis pages
        for req in ANALYTICAL_SLIDE_FIELDS:
            if req not in spec.fields or not str(spec.fields[req]).strip():
                results.append(
                    (
                        "CRITICAL",
                        "SLIDE_FIELD",
                        f"{sid}: missing required field {req} in {path}",
                    )
                )
                continue
            value = spec.fields[req]
            if is_bare_na(value) or (
                re.match(r"^n/?a\b", value, re.I) and not is_explained_na(value)
            ):
                results.append(
                    (
                        "CRITICAL",
                        "SLIDE_NA",
                        f"{sid}: {req} is unexplained N/A in {path}",
                    )
                )
            if req == "conditionality" and value.strip():
                if not (
                    CONDITIONALITY_OK.search(value)
                    or is_explained_na(value)
                    or re.search(r"baseline|可选|备用|appendix|backup|add\b|remove\b", value, re.I)
                ):
                    results.append(
                        (
                            "CRITICAL",
                            "SLIDE_COND",
                            f"{sid}: invalid conditionality {value!r} in {path}",
                        )
                    )
            if req == "parent_section":
                if is_bare_na(value):
                    results.append(
                        (
                            "CRITICAL",
                            "SLIDE_PARENT_NA",
                            f"{sid}: parent_section bare N/A in {path}",
                        )
                    )


def check_document_sections(model: ParsedTemplate, results: List[Result]) -> None:
    path = model.path
    if model.mode not in {"document", "multi_source"}:
        return
    analytical = [s for s in model.sections if s.role == "analytical" and s.level <= 3]
    # Need enough analytical section bodies
    if len(analytical) < 2:
        # Fallback: count ## headings with substantial body under shared section area
        results.append(
            (
                "CRITICAL",
                "DOC_SECTIONS",
                f"Insufficient analytical section specifications in {path}",
            )
        )
        return

    emptyish = 0
    incomplete = 0
    for sec in analytical:
        if len(sec.body.strip()) < 40:
            emptyish += 1
            results.append(
                (
                    "CRITICAL",
                    "DOC_EMPTY",
                    f"Empty/near-empty section {sec.heading!r} in {path}",
                )
            )
            continue
        needed = {"purpose", "required_content", "evidence"}
        # Accept broader coverage: purpose OR questions; analysis OR expected judgment
        soft = sec.markers_found
        has_purpose = bool(soft & {"purpose", "key_questions"})
        has_content = bool(soft & {"required_content", "analysis"})
        has_evidence = bool(soft & {"evidence", "expected_judgment"})
        if not (has_purpose and has_content and has_evidence):
            # Level-3 subsections may be thinner if parent covers — only flag ## level
            if sec.level == 2 or (sec.level == 3 and len(sec.body) > 80):
                incomplete += 1
                results.append(
                    (
                        "CRITICAL",
                        "DOC_SPEC",
                        f"Section {sec.heading!r} missing purpose/content/evidence guidance in {path}",
                    )
                )

    if emptyish == 0 and incomplete == 0 and len(analytical) >= 2:
        return
    # If every analytical section failed, already reported.


def check_budget(model: ParsedTemplate, results: List[Result]) -> None:
    if model.mode not in {"slide", "multi_source"}:
        return
    path = model.path
    budget = model.budget
    spec_ids = [s.slide_id for s in model.slides]
    text = model.text

    if not budget.baseline_ids and budget.stated_total is None:
        results.append(
            (
                "CRITICAL",
                "BUDGET_MISSING",
                f"Missing baseline_slide_ids / Total baseline declaration in {path}",
            )
        )
        return

    if budget.baseline_ids:
        if len(budget.baseline_ids) != len(set(budget.baseline_ids)):
            results.append(
                ("CRITICAL", "BUDGET_DUP", f"Duplicate IDs in baseline_slide_ids in {path}")
            )
        for bid in budget.baseline_ids:
            if bid not in spec_ids:
                results.append(
                    (
                        "CRITICAL",
                        "BUDGET_MISSING_SPEC",
                        f"baseline_slide_ids includes {bid} but no specification block in {path}",
                    )
                )
        if budget.stated_total is not None and budget.stated_total != len(
            set(budget.baseline_ids)
        ):
            results.append(
                (
                    "CRITICAL",
                    "BUDGET_MISMATCH",
                    f"Stated total baseline {budget.stated_total} != "
                    f"|baseline_slide_ids|={len(set(budget.baseline_ids))} in {path}",
                )
            )
    elif budget.stated_total is not None:
        core = [s for s in model.slides if s.slide_id.startswith("S") and s.role == "analytical"]
        if budget.stated_total != len(core):
            results.append(
                (
                    "CRITICAL",
                    "BUDGET_MISMATCH",
                    f"Stated total baseline {budget.stated_total} != "
                    f"analytical S* count {len(core)} in {path}",
                )
            )

    # Impossible section subtotals (e.g. 999)
    for m in re.finditer(
        r"(?:共|合计|小计|subtotal|总计)[^\n]{0,20}?(?:[=：:]\s*|\s+)(\d{2,4})\s*(?:页|slides?|core)?",
        text,
        re.I,
    ):
        n = int(m.group(1))
        if n >= 100:
            results.append(
                (
                    "CRITICAL",
                    "BUDGET_SUBTOTAL",
                    f"Implausible section/total count {n} in {path}",
                )
            )
    # Also catch "999 页" next to section allocation language
    for m in re.finditer(r"(\d{3,4})\s*页", text):
        n = int(m.group(1))
        if n >= 100:
            results.append(
                (
                    "CRITICAL",
                    "BUDGET_SUBTOTAL",
                    f"Implausible page count {n} 页 in {path}",
                )
            )

    backup_n = len([s for s in model.slides if s.role == "backup"])
    appendix_n = len([s for s in model.slides if s.role == "appendix"])
    for label, regex, allowed in (
        ("backup", BACKUP_RANGE_RE, backup_n),
        ("appendix", APPENDIX_RANGE_RE, appendix_n),
        ("support", SUPPORT_RANGE_RE, backup_n + appendix_n),
    ):
        m = regex.search(text)
        if not m:
            continue
        lo, hi = int(m.group(1)), int(m.group(2))
        if hi > MAX_REASONABLE_OPTIONAL_RANGE:
            results.append(
                (
                    "CRITICAL",
                    "BUDGET_RANGE",
                    f"Unreasonable {label} range {lo}-{hi} in {path}",
                )
            )
        elif allowed > 0 and hi > allowed:
            results.append(
                (
                    "CRITICAL",
                    "BUDGET_RANGE",
                    f"{label} range upper {hi} exceeds defined specs ({allowed}) in {path}",
                )
            )
        if lo > hi:
            results.append(
                ("CRITICAL", "BUDGET_RANGE", f"Invalid {label} range {lo}-{hi} in {path}")
            )

    # Range claims without Add/Remove/Merge when a numeric range is present
    if re.search(r"\b\d+\s*[–\-]\s*\d+\s*(?:页|slides?)\b", text, re.I):
        if not (budget.adds or budget.removes or budget.merges or backup_n or appendix_n):
            # Soft: only if they claim flexibility without IDs
            if re.search(r"flexible|弹性|范围", text, re.I) and not re.search(
                r"\b(?:B|A)\d+\b", text
            ):
                results.append(
                    (
                        "CRITICAL",
                        "BUDGET_RANGE_UNGROUNDED",
                        f"Numeric slide range without Add/Remove/Merge or optional IDs in {path}",
                    )
                )


def check_cross_refs(model: ParsedTemplate, results: List[Result]) -> None:
    path = model.path
    text = model.text
    defined_ex = model.exhibits
    defined_slides = {s.slide_id for s in model.slides}
    defined_secs = {s.section_id for s in model.sections if s.section_id}

    # All EX-* mentions must resolve to a definition (heading / bold schema label).
    for ref in sorted(set(EXHIBIT_ID_RE.findall(text)) - EXHIBIT_META_TOKENS):
        if ref in defined_ex:
            continue
        # Optional refs marked on every occurrence may omit full schema stubs.
        lines_with_ref = [ln for ln in text.splitlines() if ref in ln]
        if lines_with_ref and all(
            re.search(r"可选|optional|if applicable|条件模块", ln, re.I)
            for ln in lines_with_ref
        ):
            continue
        results.append(
            (
                "CRITICAL",
                "EXHIBIT_UNDEF",
                f"Exhibit {ref} referenced but not defined in {path}",
            )
        )

    # Slide refs outside headings: S404 style dangling
    # Collect IDs mentioned in prose near "slide" / 建议页 / baseline
    for ref in set(SLIDE_ID_REF_RE.findall(text)):
        if model.mode in {"slide", "multi_source"} and ref not in defined_slides:
            # Allow mentions in budget adjustments that are conditional not yet specified?
            # Strict: must have a spec block.
            if re.search(rf"\b{re.escape(ref)}\b", text):
                # Ignore if only appears inside a word - already word-bounded
                results.append(
                    (
                        "CRITICAL",
                        "SLIDE_UNDEF",
                        f"Slide {ref} referenced but not specified in {path}",
                    )
                )

    # Section IDs referenced should exist when registry non-empty
    if defined_secs:
        for ref in set(SEC_ID_RE.findall(text)):
            if ref not in defined_secs and ref not in {
                # Allow IDs only listed in heading trees inside fences
            }:
                # Heading-tree fence may list IDs without section bodies — treat tree as definition
                if re.search(
                    rf"```[\s\S]*?\b{re.escape(ref)}\b[\s\S]*?```",
                    text,
                ):
                    continue
                # Many templates list SEC-* in tree only; register fence IDs
                pass
    # Register fence tree IDs as defined sections
    fence_ids = set()
    for fence in re.finditer(r"```[\s\S]*?```", text):
        fence_ids.update(SEC_ID_RE.findall(fence.group(0)))
    defined_secs |= fence_ids
    for ref in set(SEC_ID_RE.findall(text)):
        if ref not in defined_secs and model.mode in {"document", "multi_source"}:
            # Only critical if appears as a dependency link outside tree
            if re.search(
                rf"(?:依赖|depends_on|parent_section|参见|see)\s*[^\n]*\b{re.escape(ref)}\b",
                text,
                re.I,
            ):
                results.append(
                    (
                        "CRITICAL",
                        "SEC_UNDEF",
                        f"Section {ref} referenced but not defined in {path}",
                    )
                )


def check_language(model: ParsedTemplate, results: List[Result]) -> None:
    """Report clear language conflicts; allow technical bilingual terms (R31)."""
    text = model.text
    declared = (model.declared_language or "").lower()
    if not declared:
        return
    cjk = len(re.findall(r"[\u4e00-\u9fff]", text))
    latin = len(re.findall(r"[A-Za-z]", text))
    wants_zh = any(x in declared for x in ("zh", "中文", "chinese", "cn"))
    wants_en = any(x in declared for x in ("en", "英文", "english"))
    if wants_zh and latin > cjk * 3 and cjk < 50:
        results.append(
            (
                "WARNING",
                "LANG",
                f"Declared Chinese output but Latin-dominant text in {model.path}",
            )
        )
    if wants_en and cjk > latin and latin < 80:
        results.append(
            (
                "WARNING",
                "LANG",
                f"Declared English output but CJK-dominant text in {model.path}",
            )
        )


def validate_parsed(
    model: ParsedTemplate,
    *,
    entity_list: Optional[Path] = None,
) -> List[Result]:
    results: List[Result] = list(model.parse_errors)
    if any(r[0] == "CRITICAL" for r in results):
        # Fail-closed on parse failure — still attach mode info
        results.append(("INFO", "MODE", f"mode={model.mode} (parse incomplete) for {model.path}"))
        return results

    results.append(
        (
            "INFO",
            "MODE",
            f"Detected template mode={model.mode}"
            + (f" (declared={model.declared_mode})" if model.declared_mode else "")
            + f" for {model.path}",
        )
    )

    # Mode conflict
    if model.declared_mode and model.declared_mode != model.mode:
        # Recompute structural alone for message
        results.append(
            (
                "WARNING",
                "MODE_CONFLICT",
                f"Declared mode {model.declared_mode} vs structural {model.mode} in {model.path}",
            )
        )

    check_leakage(model.text, model.path, results, entity_list)
    check_applicability_envelope(model.text, model.path, results)
    check_branding_policy(model.text, model.path, results)

    if model.mode in {"slide", "multi_source"}:
        check_slide_records(model, results)
        check_budget(model, results)
    if model.mode in {"document", "multi_source"}:
        check_document_sections(model, results)
    check_cross_refs(model, results)
    check_language(model, results)
    return results


def validate_template(
    path: Path,
    *,
    mode: Optional[str] = None,
    entity_list: Optional[Path] = None,
) -> List[Result]:
    model = parse_template(path, mode=mode)
    return validate_parsed(model, entity_list=entity_list)


# ---------------------------------------------------------------------------
# Package checks (dev)
# ---------------------------------------------------------------------------


def iter_runtime_markdown(root: Path) -> Iterable[Path]:
    """Markdown files that belong in a deploy package (exclude tests/)."""
    for path in sorted(root.rglob("*.md")):
        if "tests" in path.parts or "__pycache__" in path.parts:
            continue
        if path.name == "CHANGELOG.md":
            continue
        yield path


def validate_package(root: Path) -> List[Result]:
    results: List[Result] = []
    required = [
        root / "SKILL.md",
        root / "references" / "shared" / "quality_assurance.md",
        root / "references" / "shared" / "template_synthesis.md",
        root / "references" / "shared" / "workflow_handoff.md",
        root / "references" / "doc_mode" / "document_ingestion_and_coverage.md",
        root / "references" / "slides_mode" / "slide_ingestion_and_coverage.md",
        root / "scripts" / "quick_validate.py",
    ]
    for path in required:
        if not path.exists():
            results.append(("CRITICAL", "PKG", f"Missing required file: {path}"))
    forbidden = [
        root / "references" / "slides_mode" / "slide_visual_design_extraction.md",
        root / "references" / "slides_mode" / "layout_archetype_extraction.md",
        root / "references" / "slides_mode" / "visual_template_html_specification.md",
        root / "scripts" / "validate_visual_template.py",
        root / "examples" / "slides_mode" / "visual_template.example.html",
    ]
    for path in forbidden:
        if path.exists():
            results.append(("CRITICAL", "PKG_VISUAL_RESIDUE", f"Visual-extraction-owned file remains in Content Skill: {path}"))
    for path in root.rglob("*.html"):
        if "tests" not in path.parts:
            results.append(("CRITICAL", "PKG_HTML_RESIDUE", f"HTML visual-template artifact remains in Content Skill: {path}"))
    for path in iter_runtime_markdown(root):
        text = path.read_text(encoding="utf-8")
        fences = re.findall(r"^```", text, flags=re.M)
        if len(fences) % 2 != 0:
            results.append(("CRITICAL", "MD_FENCE", f"Unbalanced fences: {path}"))
        for match in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)", text):
            target = match.group(2).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel = target.split("#", 1)[0]
            if not rel:
                continue
            # Runtime skill should not depend on tests/ links
            if rel.startswith("tests/") or "/tests/" in rel:
                results.append(
                    (
                        "CRITICAL",
                        "PKG_TEST_LINK",
                        f"Runtime file {path} links to tests asset {target}",
                    )
                )
                continue
            resolved = (path.parent / rel).resolve()
            if not resolved.exists():
                results.append(
                    ("CRITICAL", "MD_LINK", f"Broken link {target!r} in {path}")
                )
    return results


# ---------------------------------------------------------------------------
# Reporting & CLI
# ---------------------------------------------------------------------------


def print_report(results: List[Result], *, checks_run: int) -> int:
    if checks_run <= 0:
        results = list(results) + [
            (
                "CRITICAL",
                "NO_CHECKS",
                "No package or template checks were executed; refusing PASS",
            )
        ]
    critical = [r for r in results if r[0] == "CRITICAL"]
    warnings = [r for r in results if r[0] == "WARNING"]
    infos = [r for r in results if r[0] == "INFO"]
    for level, code, msg in results:
        print(f"[{level}] {code}: {msg}")
    print("---")
    print(
        f"CHECKS_RUN={checks_run} CRITICAL={len(critical)} "
        f"WARNING={len(warnings)} INFO={len(infos)}"
    )
    print(
        "NOTE: static PASS != source-fidelity PASS != semantic de-identification PASS"
    )
    if critical:
        print("RESULT=FAIL (critical failures block release)")
        return 1
    print("RESULT=PASS (static only; not E2E / not semantic privacy proof)")
    return 0


def run_tests(root: Path) -> int:
    """Data-driven positive + negative regression (R29)."""
    failures = 0
    neg_dir = root / "tests" / "fixtures" / "negative"
    pos_dir = root / "tests" / "fixtures" / "positive"

    if not neg_dir.is_dir():
        print("[CRITICAL] NEG_MISSING: tests/fixtures/negative/ not found")
        return 1

    neg_cases = sorted(neg_dir.glob("N*.md"))
    print(f"Negative fixtures: {len(neg_cases)} (each must FAIL)")
    for path in neg_cases:
        # Optional sidecar expectation: Nxx.code.txt with expected codes
        expect_path = path.with_suffix(".codes")
        results = validate_template(path)
        critical = [r for r in results if r[0] == "CRITICAL"]
        codes = sorted({c for _, c, _ in critical})
        if not critical:
            print(f"[FAIL] {path.name} incorrectly PASSed")
            failures += 1
            continue
        if expect_path.exists():
            raw = expect_path.read_text(encoding="utf-8-sig")
            expected = {
                ln.strip().lstrip("\ufeff")
                for ln in raw.splitlines()
                if ln.strip() and not ln.startswith("#")
            }
            missing = expected - set(codes)
            if missing:
                print(
                    f"[FAIL] {path.name} missing codes {sorted(missing)}; got {codes}"
                )
                failures += 1
                continue
        print(f"[OK] {path.name} FAIL codes={','.join(codes)}")

    if pos_dir.is_dir():
        pos_cases = sorted(pos_dir.glob("P*.md"))
        print(f"Positive fixtures: {len(pos_cases)} (each must PASS)")
        for path in pos_cases:
            mode = None
            if "document" in path.name.lower() or path.name.startswith("P_doc"):
                mode = "doc"
            elif "slide" in path.name.lower() or path.name.startswith("P_slide"):
                mode = "slides"
            results = validate_template(path, mode=mode)
            critical = [r for r in results if r[0] == "CRITICAL"]
            if critical:
                codes = sorted({c for _, c, _ in critical})
                print(f"[FAIL] {path.name} unexpected FAIL codes={','.join(codes)}")
                failures += 1
            else:
                print(f"[OK] {path.name} PASS")
    else:
        print("[WARN] tests/fixtures/positive/ missing — skip positive suite")

    # Empty run must fail
    if print_report([], checks_run=0) == 0:
        print("[FAIL] empty validation incorrectly PASSed")
        failures += 1
    else:
        print("[OK] empty validation FAILed")

    print("---")
    if failures:
        print(f"RESULT=FAIL REGRESSION failures={failures}")
        return 1
    print("RESULT=PASS REGRESSION")
    return 0


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=None)
    parser.add_argument(
        "--template",
        type=Path,
        action="append",
        default=[],
        help="Validate delivery template(s) (runtime command)",
    )
    parser.add_argument(
        "--package",
        action="store_true",
        help="Validate deployable skill package (excludes tests/)",
    )
    parser.add_argument(
        "--skip-package",
        action="store_true",
        help="Deprecated alias: template-only mode; requires --template",
    )
    parser.add_argument(
        "--run-tests",
        action="store_true",
        help="Run positive+negative regression suite (dev)",
    )
    parser.add_argument(
        "--run-negative-tests",
        action="store_true",
        help="Alias for --run-tests (compat)",
    )
    parser.add_argument(
        "--mode",
        choices=["auto", "doc", "slides"],
        default="auto",
    )
    parser.add_argument(
        "--entity-list",
        type=Path,
        default=None,
        help="Optional protected entity list for leak detection",
    )
    args = parser.parse_args(list(argv) if argv is not None else None)
    root = skill_root(args.root)

    if args.run_tests or args.run_negative_tests:
        return run_tests(root)

    results: List[Result] = []
    checks_run = 0
    forced = None if args.mode == "auto" else args.mode

    # Compat: bare invocation with no flags → package check + optional walkthrough
    bare = (
        not args.template
        and not args.package
        and not args.skip_package
        and not args.run_tests
        and not args.run_negative_tests
    )

    if args.package or bare:
        results.extend(validate_package(root))
        checks_run += 1
        if bare:
            default_tpl = (
                root / "tests" / "fixtures" / "phase2_walkthrough" / "ic_deck_template.md"
            )
            # Dev convenience only — do not require tests/ for --template runtime
            if default_tpl.exists():
                results.extend(
                    validate_template(
                        default_tpl, mode=forced, entity_list=args.entity_list
                    )
                )
                checks_run += 1

    templates = list(args.template)
    if args.skip_package and not templates:
        return print_report(results, checks_run=0)

    for tpl in templates:
        results.extend(
            validate_template(tpl.resolve(), mode=forced, entity_list=args.entity_list)
        )
        checks_run += 1

    return print_report(results, checks_run=checks_run)


if __name__ == "__main__":
    sys.exit(main())
