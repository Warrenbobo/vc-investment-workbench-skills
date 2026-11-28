#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
查询证监会「资本市场电子化信息披露平台 — 公开发行辅导公示」系统。

数据源：http://eid.csrc.gov.cn/fd.html
机制：POST 表单到 /csrcfd/index_f.html（翻页用 index_{N}_f.html），返回 HTML，
      本脚本将 HTML 解析为结构化 JSON 输出到 stdout。

设计目标：
  1. HTML 永不离开本脚本——LLM 只接收干净的 JSON，节省 token。
  2. fail-closed——只要无法证明页面符合预期 schema，绝不输出「无备案」结论。

用法示例：
  python query_csrc_fd.py --company "玻色量子"
  python query_csrc_fd.py --province "北京" --page 1
  python query_csrc_fd.py --company "量子" --province "北京" --date-from "2026-06-01"
  python query_csrc_fd.py --province "深圳" --fetch-all
  python query_csrc_fd.py --province "深圳" --page 2 --limit 20

依赖：仅 Python 标准库（urllib / re / json / argparse / sys / html / datetime）。
"""

import argparse
import datetime
import html as _html
import json
import re
import sys
import urllib.parse
import urllib.request
from urllib.parse import urljoin

# ---------------------------------------------------------------------------
# 常量
# ---------------------------------------------------------------------------
BASE = "http://eid.csrc.gov.cn"
ENDPOINT = BASE + "/csrcfd/{}"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36")
TIMEOUT = 30

SCHEMA_VERSION = "0.2.0"
SOURCE_NAME = "CSRC Public Offering Counseling Disclosure"
SOURCE_URL = "http://eid.csrc.gov.cn/fd.html"

# 有效 --province 枚举（单一事实源：与 references/province-keywords.md 保持同步）
VALID_PROVINCES = (
    "北京", "天津", "河北", "山西", "内蒙古", "辽宁", "吉林", "黑龙江",
    "上海", "江苏", "浙江", "安徽", "福建", "江西", "山东", "河南",
    "湖北", "湖南", "广东", "广西", "海南", "重庆", "四川", "贵州",
    "云南", "西藏", "陕西", "甘肃", "青海", "宁夏", "新疆",
    "深圳", "大连", "宁波", "厦门", "青岛",
)

# 单列市独立监管辖区 → 所属行政省（供上层聚合语义使用）
BUREAU_SUBREGIONS = {
    "深圳": "广东",
    "大连": "辽宁",
    "宁波": "浙江",
    "厦门": "福建",
    "青岛": "山东",
}

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# 报告 PDF 路径中的发布日锚点（实测 638/638 路径均含此段）：
#   /mnt/storage/stock/pre_ipo/2026/7/7/PREIPO_F0101_V01_20260707_.../xxx.pdf
PREIPO_DATE_RE = re.compile(r"/pre_ipo/(\d{4})/(\d{1,2})/(\d{1,2})/")


# ---------------------------------------------------------------------------
# 参数校验
# ---------------------------------------------------------------------------
def validate_args(args) -> list:
    """校验命令行参数，返回错误消息列表（空列表 = 通过）。"""
    errors = []
    if args.page < 1:
        errors.append("--page 必须 >= 1（实际 {}）".format(args.page))
    if args.limit < 0:
        errors.append("--limit 必须 >= 0（实际 {}）".format(args.limit))
    if args.province is not None and args.province not in VALID_PROVINCES:
        errors.append(
            "--province '{}' 不在有效枚举中（共 {} 个），"
            "见 references/province-keywords.md".format(args.province, len(VALID_PROVINCES))
        )
    for label, val in (("--date-from", args.date_from), ("--date-to", args.date_to)):
        if val is not None and not DATE_RE.match(val):
            errors.append("{} '{}' 格式无效，需 YYYY-MM-DD".format(label, val))
    if args.date_from and args.date_to and args.date_from > args.date_to:
        errors.append(
            "--date-from ({}) 不能晚于 --date-to ({})".format(args.date_from, args.date_to)
        )
    return errors


# ---------------------------------------------------------------------------
# HTTP
# ---------------------------------------------------------------------------
def fetch_page(params: dict, page: int) -> str:
    """POST 请求辅导备案公示系统，返回 HTML 文本。

    page=1 → index_f.html；page>=2 → index_{page}_f.html
    """
    path = "index_f.html" if page <= 1 else "index_{}_f.html".format(page)
    url = ENDPOINT.format(path)
    data = urllib.parse.urlencode(params).encode("utf-8")

    req = urllib.request.Request(url, data=data, method="POST")
    req.add_header("User-Agent", UA)
    req.add_header("Content-Type", "application/x-www-form-urlencoded")
    req.add_header("Referer", SOURCE_URL)

    with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
        raw = resp.read()
    # 站点声明 charset=utf-8，直接按 utf-8 解码
    return raw.decode("utf-8", errors="replace")


# ---------------------------------------------------------------------------
# HTML 工具
# ---------------------------------------------------------------------------
def _clean(text: str) -> str:
    """去 HTML 标签 → HTML entity decode → 压缩空白。"""
    text = re.sub(r"<[^>]+>", "", text)
    text = _html.unescape(text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def _extract_pdf(row_tag: str, row_html: str):
    """从行内 onclick=downloadPdf1('path','title','date',...) 提取 PDF 信息。

    主行的 onclick 在 td[1] 上（row_html），展开行的 onclick 在 <tr> 标签上
    （row_tag），故拼接两者再搜索，任一命中即可。

    返回 (pdf_url, pdf_title, pdf_date)；未命中时三者皆为空字符串。
    注意：主行的第 3 个参数（日期）在真实站点上恒为空串，展开行才有值。
    """
    m = re.search(r"downloadPdf1\('([^']*)','([^']*)','([^']*)'", row_tag + row_html)
    if not m:
        return "", "", ""
    path, title, date = m.group(1), m.group(2), m.group(3)
    # onclick 是属性值，其中的 & 会以实体形式（&amp;）出现，须解码
    title = _html.unescape(title)
    date = _html.unescape(date)
    url = urljoin(BASE + "/", path) if path else ""
    return url, title, date


def _date_from_url(pdf_url: str) -> str:
    """从 PDF 路径的 /pre_ipo/YYYY/M/D/ 段派生发布日期（YYYY-MM-DD）；不可用时返回 ""。"""
    m = PREIPO_DATE_RE.search(pdf_url or "")
    if not m:
        return ""
    return "{}-{:02d}-{:02d}".format(int(m.group(1)), int(m.group(2)), int(m.group(3)))


def _make_report(report_type, report_title, onclick_date, pdf_url) -> dict:
    """构造报告条目，并显式记录 report_date 的来源（provenance）。

    report_date_source:
      "onclick"  — 取自 onclick 参数（展开行；实测与路径日期 157/160 一致）
      "pdf_path" — onclick 无日期时，从 PDF 路径 /pre_ipo/YYYY/M/D/ 派生
      ""         — 两者皆不可用，日期留空（不编造）
    """
    if onclick_date:
        date, src = onclick_date, "onclick"
    else:
        derived = _date_from_url(pdf_url)
        date, src = (derived, "pdf_path") if derived else ("", "")
    return {
        "report_type": report_type,
        "report_title": report_title,
        "report_date": date,
        "report_date_source": src,
        "pdf_url": pdf_url,
    }


# ---------------------------------------------------------------------------
# HTML 解析（fail-closed）
# ---------------------------------------------------------------------------
def parse_html(html: str):
    """解析辅导备案公示 HTML。

    返回:
      (records, total_pages)  — 解析成功（records 可能为空列表）
      (None, None)            — source_changed：页面结构不匹配预期 schema

    fail-closed 约定：只要无法确认页面渲染出了预期表格结构，就返回 None，
    由调用方标记 source_changed，绝不降级为「无匹配」。

    真实站点结构（2026-09 实测校准）：
      - 主行 <tr>：公司级字段（td[1]公司名 td[2]机构 td[3]备案时间 td[4]状态
        td[5]派出机构），td[6]/td[7] 为**站点标注的当前报告**的类型与标题；
        onclick 挂在 td[1] 上，其第 3 个参数（发布日期）**恒为空串**。
      - 展开行 <tr id="trN">（紧跟其主行，按时间倒序）：同一公司的**完整报告
        时间线**，onclick 挂在 <tr> 标签上，第 3 个参数**是真实发布日期**，
        td[6]/td[7] 为该期报告的类型与标题。
      - 主行报告会在展开行中**重复出现一次**（该次带真实日期）。

    因此 reports[] 按 pdf_url 合并去重、互补字段；主行报告为站点标注的当前
    报告，置于首位并标 is_latest=true，其余按站点给定顺序（由新到旧）。
    """
    # 总页数（无匹配时默认 1）
    m = re.search(r"共<b>(\d+)</b>页", html)
    total_pages = int(m.group(1)) if m else 1

    table = re.search(r'<table class="m-table2[^"]*">(.*?)</table>', html, re.DOTALL)
    if not table:
        return None, None

    # 同时捕获 <tr ...> 标签与其内容，以区分主行/展开行（id="trN" 在标签上）
    rows = re.findall(r'(<tr[^>]*>)(.*?)</tr>', table.group(1), re.DOTALL)
    if not rows:
        return None, None

    records = []

    for tr_tag, row_html in rows:
        if "<th" in tr_tag or "<th" in row_html:
            continue

        tds = re.findall(r'<td[^>]*>(.*?)</td>', row_html, re.DOTALL)
        if len(tds) < 7:
            continue

        pdf_url, pdf_title, pdf_date = _extract_pdf(tr_tag, row_html)
        report = _make_report(
            _clean(tds[6]),
            pdf_title or (_clean(tds[7]) if len(tds) >= 8 else ""),
            pdf_date,
            pdf_url,
        )
        # 展开行中存在无 PDF、无类型、无标题的空占位行，不计入时间线
        has_content = bool(report["pdf_url"] or report["report_title"]
                          or report["report_type"])
        is_expand = ('id="tr' in tr_tag)

        if not is_expand:
            # 主行 → 新公司；其报告为站点主行所示条目（日期通常需从路径派生）
            record = {
                "company_name": _clean(tds[1]),
                "agency": _clean(tds[2]),
                "filing_date": _clean(tds[3]),
                "status": _clean(tds[4]),
                "bureau": _clean(tds[5]),
                "match_type": "fuzzy_unique",
                "reports": [],
                "_main": report if has_content else None,
            }
            records.append(record)
        else:
            # 展开行 → 归入最近的主行
            if records and has_content:
                records[-1]["reports"].append(report)

    # 合并主行报告与展开行报告：按 pdf_url（退化用标题）去重并互补字段
    for record in records:
        main_rep = record.pop("_main", None)
        ordered, index = [], {}

        for rep in ([main_rep] if main_rep else []) + record["reports"]:
            key = rep.get("pdf_url") or rep.get("report_title")
            if key and key in index:
                prev = ordered[index[key]]
                for field in ("report_type", "report_title", "report_date",
                              "report_date_source", "pdf_url"):
                    if not prev.get(field) and rep.get(field):
                        prev[field] = rep[field]
                continue
            if key:
                index[key] = len(ordered)
            ordered.append(rep)

        # is_latest = report_date 最大者（YYYY-MM-DD 字符串可字典序比较）；
        # 日期并列或无日期时取站点顺序更靠前者。不使用「主行即最新」的假设——
        # 实测站点主行可能滞后于展开行中的更新报告。
        latest_pos, best = 0, ""
        for pos, rep in enumerate(ordered):
            d = rep.get("report_date") or ""
            if d > best:
                best, latest_pos = d, pos
        for pos, rep in enumerate(ordered):
            rep["is_latest"] = (pos == latest_pos)

        record["reports"] = ordered
        record["latest_report"] = ordered[latest_pos] if ordered else None

    return records, total_pages


# ---------------------------------------------------------------------------
# 公司匹配
# ---------------------------------------------------------------------------
def _norm_name(s: str) -> str:
    """公司名归一化（仅去空白，用于 exact 比对）。"""
    return re.sub(r"\s+", "", s or "")


def resolve_match(records: list, company_arg: str) -> str:
    """判定 --company 模糊搜索的匹配类型，就地写入 records[].match_type。

    返回:
      "ok"        — 唯一确定（exact 或 fuzzy_unique）
      "ambiguous" — 多个候选且无 exact 命中，调用方须报 ambiguous_match
    """
    if not records:
        return "ok"

    if len(records) == 1:
        records[0]["match_type"] = (
            "exact" if _norm_name(records[0]["company_name"]) == _norm_name(company_arg)
            else "fuzzy_unique"
        )
        return "ok"

    exact = [r for r in records
             if _norm_name(r["company_name"]) == _norm_name(company_arg)]
    if len(exact) == 1:
        for r in records:
            r["match_type"] = "exact" if r is exact[0] else "fuzzy_unique"
        return "ok"

    # 多个候选且无唯一 exact 命中（含 exact 命中多条的同名重号情形）
    return "ambiguous"


# ---------------------------------------------------------------------------
# 输出
# ---------------------------------------------------------------------------
def _base_result() -> dict:
    return {
        "schema_version": SCHEMA_VERSION,
        "status": None,
        "source": {
            "name": SOURCE_NAME,
            "url": SOURCE_URL,
            "fetched_at": datetime.datetime.now(
                datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        },
        "query": {},
        "pagination": {},
        "records": [],
        "warnings": [],
        "error": None,
    }


def _emit(result: dict):
    """以 UTF-8 输出 JSON（中文不转义）。"""
    try:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    print(json.dumps(result, ensure_ascii=False, indent=2))


def _fail(result: dict, status: str, code: str, message: str, candidates=None):
    """填充错误状态并输出。"""
    result["status"] = status
    result["error"] = {"code": code, "message": message}
    if candidates is not None:
        result["error"]["candidates"] = candidates
    _emit(result)


# ---------------------------------------------------------------------------
# 主流程
# ---------------------------------------------------------------------------
def build_params(args) -> dict:
    """构造 POST 表单参数。"""
    params = {"isfilter": "true"}
    if args.company:
        params["keyWord1"] = args.company
    if args.province:
        params["keyWord"] = args.province
    if args.date_from:
        params["startDate"] = args.date_from
    if args.date_to:
        params["endDate"] = args.date_to
    return params


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="查询证监会辅导备案公示系统，输出结构化 JSON。")
    parser.add_argument("--company", help="公司名模糊搜索（映射 keyWord1）")
    parser.add_argument("--province",
                        help="省市枚举（映射 keyWord，见 references/province-keywords.md）")
    parser.add_argument("--date-from", help="备案起始日期 YYYY-MM-DD（映射 startDate）")
    parser.add_argument("--date-to", help="备案截止日期 YYYY-MM-DD（映射 endDate）")
    parser.add_argument("--page", type=int, default=1, help="页码（默认 1）")
    parser.add_argument("--limit", type=int, default=0, help="最多返回记录数（0=不限制）")
    parser.add_argument("--fetch-all", action="store_true",
                        help="自动遍历全部页面并合并结果（与 --company 组合时匹配判定在合并后进行）")
    args = parser.parse_args(argv)

    result = _base_result()
    result["query"] = {
        "company": args.company,
        "province": args.province,
        "date_from": args.date_from,
        "date_to": args.date_to,
        "page": args.page,
        "fetch_all": args.fetch_all,
    }

    # --- 1. 参数校验 ---
    errors = validate_args(args)
    if errors:
        _fail(result, "invalid_input", "INVALID_ARGS", "; ".join(errors))
        return

    # --fetch-all 语义为「整池遍历」，必须从第 1 页起；忽略 --page 并提示
    if args.fetch_all and args.page != 1:
        result["warnings"].append(
            "--fetch-all 已指定，--page {} 被忽略，改从第 1 页起遍历".format(args.page))
    start_page = 1 if args.fetch_all else args.page

    # --- 2. 首页请求 ---
    try:
        html = fetch_page(build_params(args), start_page)
    except Exception as e:  # noqa: BLE001 — 网络/超时/DNS 统一归入 network_error
        _fail(result, "network_error", "REQUEST_FAILED", "请求失败: {}".format(e))
        return

    # --- 3. 服务器明确返回无数据 ---
    if "没有查询到数据" in html:
        result["status"] = "no_match"
        result["pagination"] = {
            "current_page": start_page,
            "total_pages": 0,
            "pages_fetched": 1,
            "complete": True,
            "records_returned": 0,
        }
        _emit(result)
        return

    # --- 4. 首页解析（fail-closed） ---
    try:
        records, total_pages = parse_html(html)
    except Exception as e:  # noqa: BLE001
        _fail(result, "parse_error", "PARSE_EXCEPTION", "解析异常: {}".format(e))
        return

    if records is None:
        _fail(result, "source_changed", "EXPECTED_TABLE_NOT_FOUND",
              "CSRC page structure did not match expected schema")
        return

    # --- 5. 全量分页 ---
    pages_fetched = 1
    if args.fetch_all and total_pages > 1:
        for p in range(2, total_pages + 1):
            try:
                page_html = fetch_page(build_params(args), p)
            except Exception as e:  # noqa: BLE001
                result["warnings"].append(
                    "第 {} 页请求失败（{}），已停止翻页；结果不完整".format(p, e))
                break

            if "没有查询到数据" in page_html:
                result["warnings"].append(
                    "第 {} 页返回「没有查询到数据」，已停止翻页；结果可能不完整".format(p))
                break

            try:
                more, _ = parse_html(page_html)
            except Exception as e:  # noqa: BLE001
                result["warnings"].append(
                    "第 {} 页解析异常（{}），已停止翻页；结果不完整".format(p, e))
                break

            if more is None:
                result["warnings"].append(
                    "第 {} 页结构不匹配预期 schema，已停止翻页；结果不完整".format(p))
                break

            records.extend(more)
            pages_fetched = p

    # --- 6. 公司匹配判定（在合并全部页之后进行） ---
    if args.company:
        if resolve_match(records, args.company) == "ambiguous":
            result["pagination"] = {
                "current_page": start_page,
                "total_pages": total_pages,
                "pages_fetched": pages_fetched,
                "complete": pages_fetched >= total_pages,
                "records_returned": 0,
            }
            _fail(result, "ambiguous_match", "AMBIGUOUS_MATCH",
                  "'{}' 匹配到 {} 个候选，无法唯一确定目标公司；"
                  "请使用完整法定名称后重试".format(args.company, len(records)),
                  candidates=[r["company_name"] for r in records])
            return

    # --- 7. 截断 ---
    if args.limit > 0:
        records = records[:args.limit]

    # --- 8. 输出成功 ---
    result["status"] = "success"
    result["pagination"] = {
        "current_page": start_page,
        "total_pages": total_pages,
        "pages_fetched": pages_fetched,
        "complete": pages_fetched >= total_pages,
        "records_returned": len(records),
    }
    result["records"] = records
    _emit(result)


if __name__ == "__main__":
    main()
