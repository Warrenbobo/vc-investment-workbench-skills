---
name: csrc-fd-scraper
description: Use when 查询企业 IPO 辅导备案进度——按公司名/省市/日期检索辅导机构、备案时间、辅导状态及公示报告 PDF。仅覆盖辅导备案阶段；不含交易所受理/问询/上市委审议/证监会注册/发行上市等后续阶段。
---

# 证监会辅导备案查询（csrc-fd-scraper）

从证监会「资本市场电子化信息披露平台 — 公开发行辅导公示」系统（http://eid.csrc.gov.cn/fd.html）检索企业 **IPO 辅导监管**进度与相关公示报告，返回**结构化 JSON**（非原始 HTML）。

核心设计：HTML 永不离开脚本——由 `scripts/query_csrc_fd.py` 完成「HTTP 请求 → HTML 解析 → JSON 输出」，LLM 只读取干净的 JSON，节省 token 并避免自解析网页结构。

## When to Use

- 需查询某目标公司或可比公司的 **IPO 辅导备案**进度、辅导机构、备案时间、辅导状态时
- 需按省市（派出机构）浏览/枚举辅导企业池时
- 需获取辅导备案 / 辅导进展 / 辅导验收报告 PDF 原文链接时

**不适用**：查询交易所 IPO 受理、问询、上市委审议、证监会注册、发行上市等后续阶段——本数据源不覆盖这些阶段。

> 典型高频场景：`vc-investment-assessment` 执行「上市计划节奏评估」时，会对目标公司与每家可比公司逐一调用本 skill。但本 skill 是独立能力，任何需要辅导备案数据的任务都可使用。

## Prerequisites

- Python 3（脚本仅用标准库，无第三方依赖）
- 本机可访问 http://eid.csrc.gov.cn

## Error Model & Status Taxonomy

脚本输出的**首字段为 `status`**。下游**必须先校验 `status`，再消费 `records`**。

| status | 含义 | records | error | 下游行为 |
|---|---|---|---|---|
| `success` | 查询成功且有结果 | 非空 | null | 正常消费 |
| `no_match` | 查询成功，服务器明确返回无匹配 | `[]` | null | 可结论「该公司/该条件下无辅导备案」 |
| `invalid_input` | 参数校验失败 | `[]` | `{code, message}` | 修正参数后重试 |
| `network_error` | 网络 / 超时 / DNS 失败 | `[]` | `{code, message}` | 重试或稍后再查 |
| `blocked` | 反爬 / WAF 拦截 | `[]` | `{code, message}` | 切换网络或稍后重试 |
| `source_changed` | 页面结构不匹配预期 schema | `[]` | `{code, message}` | ❌ **禁止**推断「无备案」；须报告给开发者 |
| `parse_error` | HTML 解析异常 | `[]` | `{code, message}` | 报告给开发者 |
| `ambiguous_match` | 公司名匹配到多个候选 | `[]` | `{code, candidates}` | 请求用户给出完整法定名称 |

**核心原则：fail-closed。** 只要无法证明页面符合预期 schema，脚本绝不输出「无备案」结论。`records=[]` 只有在 `status=no_match` 时才代表「查无此公司」。

> `source_changed` 与 `no_match` 的区别在投研语义上是关键的：前者是「数据源不可用」，后者是「公司未进入辅导」。二者绝不可互相替代。

## Company Matching Rules

`--company` 执行服务器端**模糊搜索**。脚本按下述优先级判定并在每条 record 写入 `match_type`：

1. **`exact`** — 公司名与 `--company` 完全一致（归一化后去空白比对）→ 唯一确定
2. **`fuzzy_unique`** — 结果恰好 1 条但非完全一致 → 可消费，但须意识到是模糊命中
3. **`ambiguous`** — 结果 ≥2 条且无唯一 exact 命中 → 脚本返回 `status=ambiguous_match`、`records=[]`、`error.candidates` 列出全部候选

> ❌ Agent 在 `ambiguous_match` 状态下**禁止**自行挑选「最像的那家」。应向用户列出候选名称，请其给出完整法定名称后重试。
>
> 若模糊结果中含唯一 exact 命中，按 exact 处理，其余条目标记 `fuzzy_unique`（便于上层区分目标公司与同名干扰项）。

## How to Run

脚本位于本 skill 目录下的 `scripts/query_csrc_fd.py`。通过 `terminal` 工具调用：

```
terminal(command="python <skill_dir>/scripts/query_csrc_fd.py --company \"玻色量子\"", timeout=60)
```

## 参数映射

| 脚本参数 | POST 字段 | 说明 |
|---|---|---|
| `--company` | `keyWord1` | 公司名模糊搜索（**最常用**，跨省市） |
| `--province` | `keyWord` | 派出机构枚举，须精确匹配 `references/province-keywords.md` |
| `--date-from` | `startDate` | 备案起始日期，格式 YYYY-MM-DD |
| `--date-to` | `endDate` | 备案截止日期，格式 YYYY-MM-DD |
| `--page` | URL 后缀 | 页码；≥2 时 POST 到 `index_{N}_f.html` |
| `--limit` | — | 最多返回记录数（0 = 不限制） |
| `--fetch-all` | — | 自动遍历全部页面并合并；`pagination.complete` 标识完整性 |

参数校验在脚本层完成（非法值直接返回 `invalid_input`，不发请求）：日期格式、`date_from ≤ date_to`、`page ≥ 1`、`limit ≥ 0`、`province` 枚举白名单。

## Output Schema

```json
{
  "schema_version": "0.2.0",
  "status": "success",
  "source": {"name": "...", "url": "...", "fetched_at": "2026-09-12T00:00:00Z"},
  "query": {"company": null, "province": null, "date_from": null, "date_to": null,
            "page": 1, "fetch_all": false},
  "pagination": {"current_page": 1, "total_pages": 5, "pages_fetched": 5,
                 "complete": true, "records_returned": 81},
  "records": [
    {
      "company_name": "...", "agency": "...", "filing_date": "...",
      "status": "...", "bureau": "...", "match_type": "exact",
      "reports": [
        {"report_type": "...", "report_title": "...", "report_date": "...",
         "report_date_source": "onclick", "pdf_url": "...", "is_latest": true}
      ],
      "latest_report": {"...": "== reports[] 中 is_latest=true 的那一项"}
    }
  ],
  "warnings": [],
  "error": null
}
```

数据模型为两层 MECE 结构：**公司级事实**（`company_name` / `agency` / `filing_date` / `status` / `bureau` / `match_type`）与**报告级事实**（`reports[]`）。`latest_report` 仅为 `reports[]` 的派生便捷字段，**不是第二套数据模型**——需完整时间线时读 `reports[]`。

**`reports[]` 的排序与标记规则（实测校准）：**

- 顺序为站点给定顺序：主行所示条目在前，其后是展开行（通常由新到旧）。
- `is_latest` 由 **`report_date` 最大值**判定，日期并列或无日期时取站点顺序更靠前者。**不使用「主行即最新」的假设**——实测站点主行可能滞后于展开行中的更新报告（曾观察到主行为「第九期」而展开行首条已是「第十期」）。
- `report_date_source` 标明日期来源：`onclick`（站点给出的发布日期）、`pdf_path`（由 PDF 路径 `/pre_ipo/YYYY/M/D/` 段派生）、`""`（不可用，留空）。**`pdf_path` 为派生值**，如需审计应回溯 `pdf_url`。

**`pagination` 语义：**

`complete=true` 仅当已抓取页数 ≥ `total_pages`。**未携带 `--fetch-all` 时 `complete` 恒为 false**（只取了一页）；此时不得声称「已枚举全部企业」。`--fetch-all` 语义为整池遍历，会忽略 `--page` 并从第 1 页起抓取（忽略动作会记入 `warnings`）。

## Procedure

1. **确定检索意图**：查特定公司（`--company`）还是浏览某地企业池（`--province`）。
2. 若用 `--province`，先加载 `references/province-keywords.md` 核对 keyword 精确值。
3. 通过 `terminal` 调用脚本，读取返回 JSON。
4. **先读 `status`**：非 `success` / `no_match` 时不得消费 `records`，按 Error Model 表处理。
5. 读 `records[]`：公司级字段 + `reports[]` 报告时间线 + `match_type`。日期取 `report_date`，并留意 `report_date_source`（`pdf_path` 为派生值）。
6. 需枚举完整企业池时：加 `--fetch-all`（会忽略 `--page`、从第 1 页起遍历），并校验 `pagination.complete == true`；为 false 时须向用户说明结果不完整（`warnings` 中会说明中断原因）。
7. 如需报告原文，用 `reports[].pdf_url` 下载 PDF。

## Pitfalls

- `--province` 必须**逐字精确**匹配枚举值，错一个字（如「北京」写成「北京市」）会被脚本校验拦下（`invalid_input`）；服务器端同样返回「没有查询到数据」。
- 站点有反爬（阿里云 `acw_tc` cookie），脚本已带 UA + Referer；偶发超时重试即可。
- **GET 查询参数会被服务器忽略**，必须走 POST（脚本已封装）。
- `report_title` 取自 onclick 参数（完整标题）；HTML 表格 `td` 内的文本是被截断的展示版。
- `filing_date` 是辅导备案登记日期，可能早于报告发布日期；报告的实际发布节奏看 `reports[].report_date`。
- **主行的报告日期字段在真实站点上恒为空**（`downloadPdf1` 的第 3 参为空串）。此时脚本从 PDF 路径的 `/pre_ipo/YYYY/M/D/` 段派生日期，并以 `report_date_source=pdf_path` 标明来源；两者皆不可用时 `report_date` 留空，**不编造**。
- **站点主行可能滞后于展开行**：主行所示报告不保证是最新的一份。`is_latest` 由 `report_date` 最大值判定，而非「主行即最新」。
- 脚本**不做重试**：网络失败返回 `network_error`，由调用方决定是否重试（避免在上层批量查询时形成对站点的高频重试）。

### 解释规则（写入投研结论前必须遵守）

- **辅导备案 ≠ IPO 申请已受理**。本数据源仅反映辅导监管阶段，不代表交易所已受理其 IPO 申请。
- **辅导完成 / 验收 ≠ 符合发行上市条件**。辅导验收评价的是辅导工作开展情况与成效，不对辅导对象是否符合发行上市条件作实质性判断。
- 本 skill **不覆盖**交易所受理、问询、上市委审议、证监会注册、发行上市等后续阶段。
- 因此引用本 skill 数据时，应表述为「已进入 IPO 辅导（备案 / 验收）」，**不得**表述为「IPO 已进入审核」或「已符合上市条件」。

## Verification

**Fixture-based 回归（离线，核心正确性依据）：**

```
terminal(command="python <skill_dir>/tests/test_query.py", timeout=60)
```

三层覆盖：

1. **真实抓取样本（权威契约）** — `tests/fixtures/real_*.html`，2026-09 从 eid.csrc.gov.cn 实抓，断言公司字段、报告时间线、去重、日期来源、`is_latest` 规则。
2. **合成边界样本** — 多候选歧义 / 站点改版 / WAF 拦截 / 无匹配 / 非法参数 / 翻页中断 / HTML entity / 相对路径 URL。
3. **跨用例不变量** — 每份报告 `pdf_url` 唯一、`is_latest` 恰好 1 条且对应最大日期、`report_date_source` 取值合法。

> 站点改版导致本套件失败时：以新抓样本为准更新 fixture，而非放宽断言。
> 真实样本会随时间过期（列表页内容变动），应定期重抓刷新。

**Live smoke test（联网，验证连通性与线上契约一致性）：**

```
python <skill_dir>/scripts/query_csrc_fd.py --company "玻色量子"
```

预期 `status=success`，`records` 含 `company_name = 北京玻色量子科技股份有限公司`、`agency = 国泰海通证券股份有限公司`、`filing_date = 2026-07-06`、`bureau = 北京证监局`；`reports[0]` 为辅导备案报告，`report_date=2026-07-07`（`report_date_source=pdf_path`）。若返回 `source_changed`，说明线上 DOM 已变，须抓取真实 HTML 更新 fixtures。

**Live integration（联网，验证全量分页）：**

```
python <skill_dir>/scripts/query_csrc_fd.py --province "北京" --fetch-all
```

预期 `pagination.complete=true`、`pages_fetched == total_pages`、跨公司 `pdf_url` 无重复。
