#!/usr/bin/env python3
"""Classify canonical pagination-design instructions for deterministic policy tests.

Natural-language intent remains an agent judgment. This helper only recognizes common,
explicit Chinese waiver phrases; absence of a match means the default design document is
required. Ambiguous or negated wording must never be treated as a waiver.
"""
from __future__ import annotations
import re

WAIVER_PHRASES = (
    "直接输出投资建议书",
    "直接生成投资建议书",
    "直接输出完整投资建议书",
    "直接生成完整ic deck",
    "直接生成完整 IC Deck",
    "无需结构设计",
    "不需要结构设计",
    "无需分页结构设计",
    "不需要分页结构设计",
    "跳过分页结构设计",
    "跳过分页设计文档",
    "跳过分页设计和用户确认",
    "无需我确认结构",
    "不需要我确认结构",
    "无需用户确认结构",
    "直接输出完整ic deck",
    "直接输出完整 IC Deck",
)
NEGATION_PREFIX = re.compile(r"(?:不要|不应|不能|不可|别|避免)\s*$")


def classify_pagination_design_request(text: str) -> str:
    """Return 'explicitly_skipped' only for clear, non-negated waiver phrases."""
    compact = re.sub(r"\s+", " ", text or "").strip()
    if not compact:
        return "required_by_default"
    # A direct instruction not to skip/waive takes precedence over a phrase match.
    if re.search(r"(?:不要|不应|不能|不可|别)\s*(?:跳过|省略|取消)\s*(?:分页结构设计|分页设计文档|结构确认)", compact):
        return "required_by_default"
    for phrase in WAIVER_PHRASES:
        start = 0
        while True:
            idx = compact.find(phrase, start)
            if idx < 0:
                break
            prefix = compact[max(0, idx - 6):idx]
            if not NEGATION_PREFIX.search(prefix):
                return "explicitly_skipped"
            start = idx + len(phrase)
    return "required_by_default"


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("text")
    args = parser.parse_args()
    print(classify_pagination_design_request(args.text))
