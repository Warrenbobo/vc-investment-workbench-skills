# 模板级适用性契约（Applicability Envelope）

本文件定义**模板整体**可迁移范围，以及到章节 / Slide / Exhibit 的传递规则。与来源属性、强制性属性正交——三者不得混为同一互斥标签。

## 五个判定维度（推导 Envelope，非行业标签）

| 维度 | 判断问题 | 作用 |
|---|---|---|
| 投资决策类型 | 是否服务于同类股权投资与投委会决策？ | 任务是否同构 |
| 核心论证链 | 技术/需求/产品兑现/竞争/财务/估值/风险等论证关系是否实质同构？ | **最重要边界** |
| 企业发展阶段 | 技术验证、商业化、收入形成与融资阶段是否相近？ | 证据与预测结构能否迁移 |
| 商业化与证据机制 | 产品验证、客户导入、收入确认、供应链、壁垒等如何被证明？ | 方法与 Exhibit 是否适用 |
| 机构及交易约束 | 是否依赖特定审批、监管或交易安排？ | 主结构 vs conditional 模块 |

行业名称可描述典型场景，**不能单独**决定适用范围。同属「硬科技」但证据机制不同 → 不得自动同构。

## 三个适用层次（写进模板）

| 层次 | 含义 | 下游动作 |
|---|---|---|
| **Core-fit** | 核心投决问题与论证链一致；主要替换证据与对象 | 直接使用主结构 |
| **Adapt-fit** | 论证链仍成立；部分技术验证/商业模式/行业图/条款须替换或关闭 | 按 conditional 启停模块 |
| **Out-of-scope** | 论证路径或关键证据机制明显不同 | 不应直接套用；需重写多个核心章节 |

禁止用未经测试的「相似度 > 80%」类任意阈值。

## 正交三字段（模块级，R35）

对每个实质章节 / Slide / Exhibit：

| 字段 | 取值 | 含义 |
|---|---|---|
| `origin_status` | observed / inferred / recommended | **来源属性**：从哪来 |
| `applicability_class` | core-transferable / industry-specific / institutional / optional | **适用性属性**：对谁成立 |
| `conditionality` | required / recommended / conditional + 触发条件 | **强制性**：在 Envelope 内是否必须 |

说明：

- 同一模块可以同时是 observed + industry-specific + conditional（不再互斥）。
- **`required` = 在本模板有效适用范围内 required**，不是对所有投资项目全局 mandatory。
- `source-observed` 旧标签废止为独立 applicability_class；其含义迁入 `origin_status=observed`。

## 层级传递（Template → … → Exhibit，R36）

1. **模板 Envelope** 决定哪些项目可进入 Core-fit / Adapt-fit。
2. **章节 / Slide / Exhibit** 的 conditionality 决定适配时启用什么。
3. 下层不得**无依据**扩大上层范围（例如把 industry-specific 升格为对所有 Core-fit 项目的全局 required）。
4. 下层可将范围**收窄**为 conditional，并写明：触发条件、可替换部分、不适用时的处理（跳过 / 替换 / 降级为 N/A+理由）。
5. Slides Mode 的内容布局指导（如区域关系、信息层级和阅读顺序）可比具体论证模块具有更广的复用范围；但这不包括色彩、字体、背景、装饰元素或其他视觉设计系统。**不得**因内容布局通用而扩大论证 Envelope。

## Template Fit Check（下游选用，R37）

面对新标的，按序回答：

1. 投资决策类型是否同类？
2. 核心论证链是否保留（不必行业名相同）？
3. 发展阶段与关键证据机制是否兼容？
4. 是否需要重写多个核心章节才能使用？

然后给出 **Core-fit / Adapt-fit / Out-of-scope** 之一，并列出须启停的 conditional 模块。用户要求更广用途时，**不得**凭空加入源材料不支持的通用投委会框架。

## 模板正文最低声明（可机读）

在「用途 / 适用范围」中至少包含：

```text
applicability_envelope:
  decision_type: ...
  argument_chain: ...
  stage_profile: ...
  evidence_mechanisms: ...
  institutional_or_deal_constraints: ...
  core_fit: ...
  adapt_fit: ...
  out_of_scope: ...
```

可用中文标签等价书写（核心适用 / 有条件适用 / 不宜直接适用），但三个层次与五维依据必须齐全。仅写「适用于硬科技/半导体」而无论证链与边界 → 不合格。
