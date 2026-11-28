# 10 — Revision, Review and Incremental Updates

## 1. Purpose

Maintain Wiki integrity as sources change, users edit pages and new knowledge arrives. The agent must preserve history, avoid overwriting human work and ensure that related records move through one consistent authoritative change boundary.

## 2. Revision model

The service should version together the relevant page body, observations, events, citations, relationships, calculations and review scope. The agent must use actual service revision IDs and expected-revision checks; it must not invent version numbers.

A stable page ID is separate from its path and title. A revision is separate from a source version. A source update does not automatically mean the Wiki page is updated.

## 3. Default review states

- New or materially changed content defaults to `review_required`.
- `validated` applies only to the exact content/revision/evidence scope recorded by an authorized reviewer or approved process.
- `rejected` is determined by a human/authorized reviewer, not inferred from task failure.
- Task failure, parser error, missing source or rejected proposal is not the same as content rejection.
- Automatic validation remains disabled unless a separate independent-check policy and qualification test are approved.
- Mixed pages must not display whole-page validation when only part of the content was reviewed.
- Newly added content does not inherit adjacent text's validation.

## 4. Authorized submission sequence

1. Confirm the task explicitly authorizes the relevant write/submit operation.
2. Read the current target page/record revision and any pending proposal.
3. Prepare a minimal content delta; preserve human-authored material not targeted by the task.
4. Identify every affected page, canonical record, observation, event, relationship and citation.
5. Check all expected revisions.
6. Validate evidence, taxonomy, entity identity, calculation and cross-page consistency.
7. Submit related changes as one consistent change set where the service supports it.
8. Retrieve the authoritative persistence receipt and revision IDs.
9. Retrieve file projection status separately.
10. Confirm `review_required` and the exact changed scope.
11. Report failures or partial outcomes.

Do not write directly over an existing page as a shortcut around expected-revision and change-set checks.

## 5. Concurrency and human edits

If expected revision differs from the current revision:

- Stop the stale submission.
- Retrieve the latest revision and identify the human or external changes.
- Compare the new source-derived proposal with the updated page.
- Reconcile the delta without deleting human edits.
- Re-run relevant checks and prepare a new proposal against the refreshed expected revision.
- If the conflict cannot be resolved safely, leave the proposal blocked and ask for review.

Never automatically choose the model's proposal over a human edit.

## 6. Multi-page consistency

If an operation affects multiple pages that share canonical values or event histories, submit them as a coordinated change set with one authoritative commit boundary. Do not allow a half-updated ownership table, entity profile and related summary to appear as a consistent new state.

For example, a capital event may affect W02 ownership history, a current canonical cap table, W01 registered capital/shareholder display and W04 incentive context. The authoritative ownership record must be updated once; dependent pages reference or project it.

## 7. Incremental source changes

When a source is added, corrected, superseded or withdrawn:

1. Identify the exact source version and change type.
2. Find Wiki claims/records that depend on that source version.
3. Identify only the affected pages and canonical records.
4. Check whether another source independently supports the same claim.
5. Prepare targeted review/update proposals; do not rewrite the whole Wiki or unrelated reports.
6. Preserve the old source/page revisions and prior support links.
7. Mark source availability, stale references or missing evidence visibly.
8. Report the impact scope and unresolved dependencies.

A source withdrawal does not automatically prove the underlying claim is false. Preserve the fact that the source was withdrawn and reassess remaining support.

## 7a. Version release table（版本发布表）

每个承载实质内容的 Wiki 页面，在文档开头维护一张 version release table，每行登记一次修改，三要素必填：

| 字段 | 说明 |
|---|---|
| 修改时间 | 本次变更发生的日期/时间 |
| 修改内容 | 修改了什么地方（页面 / 章节 / 记录 / 数据） |
| 关联操作 | 因何发起本次修改（补充尽调资料 / 用户要求修改 / 来源变更 / 勘误等） |

约束：

- 追加式（append-only）：只新增行，不重写历史行。
- 它是跨多轮尽调更新的过程记录，用于追溯「这一轮因何动了哪里」；不是服务端 revision 历史的替代。
- analysis 工作区（vc-investment-workbench）的修订日志沿用同一三要素口径，保证 Wiki 与 analysis 的版本历史可对齐。

## 8. External edits and file projection

If external Markdown editing is supported, treat imported changes as a pending revision. Compare the external file with the current authoritative revision and any pending projection. Identify conflicts and do not silently overwrite either side.

Moving/renaming a page should preserve stable identity, history and links. A previous managed projection may remain as a historical location or redirect. Do not delete a user-created file, overwrite an unmanaged file or use a path collision as permission to replace it.

## 9. Split, merge and taxonomy changes

For page split/merge:

- Document the reason and mapping of content.
- Preserve old page IDs/history or resolvable redirect relationships as required by service behavior.
- Preserve source citations and inbound links.
- Avoid merging same-name entities without identity evidence.
- Retain conflicts and different scopes.

For taxonomy version changes:

- Record old/new taxonomy versions.
- Provide a mapping and difference report.
- Do not silently rewrite existing category IDs, extension definitions or review records.
- Obtain the required product/owner approval for changes to default taxonomy semantics.

## 10. Idempotency and recovery

Retries must not create duplicate pages, duplicate events, duplicate proposals or repeat a completed submission. Reuse the original task identity/idempotency key and cumulative budget. Preserve completed results when a later stage fails.

Report each state separately:

- Task execution.
- Proposal creation.
- Authoritative save.
- File projection.
- Human review.

A projection failure after authoritative save is not the same as a failed save. A proposal created but not persisted is not a completed Wiki update.

## 11. Review reporting

For every review-related report, identify:

- Page/record ID.
- Revision ID.
- Exact reviewed content scope.
- Evidence/source versions included.
- Reviewer or approved process identity where available.
- Decision and date.
- Open issues and limitations.

Do not generalize a narrow review decision to the entire page or company Wiki.

Contribution briefs and the service-generated evidence table belong to the exact revision and review scope. A brief edit creates a new review_required revision. Source renaming or withdrawal must not rewrite historical table names or erase evidence. Keep the generated evidence region intact during external body edits; report conflicts rather than discarding user edits.
