---
name: contract-drafting-review
description: "Use this skill whenever the user wants to draft, classify, revise, or review a Chinese contract, agreement, training agreement, course sales agreement, course development service contract, expert labor service agreement, or cooperation proposal for the company's education/training/research business. This skill must be used even if the user only says they want a contract template, asks to reuse an old contract, asks for legal review, or provides rough business facts. It routes the matter to the right contract type, asks a one-shot detailed questionnaire, drafts from historical company patterns, then produces a risk review report."
---

# Contract Drafting And Review

This skill drafts and reviews company contract documents using the historical contract patterns in this skill. It is optimized for Chinese education, training, research-practice, course sales, course development, expert labor, and cooperation-proposal scenarios.

It does not replace legal counsel. It produces a structured draft, risk review, and escalation list.

## Core Rules

1. Classify first. Do not draft until you identify the document type or ask the user to choose.
2. Ask with a one-shot questionnaire. Do not conduct a long one-question-at-a-time interview unless the user explicitly asks for that mode.
3. Every key questionnaire item must guide contract writing, not just collect data. It must explain why the field matters, what the user must confirm, which historical project is relevant, what a contract-grade reference clause could look like, and how the user can adopt or modify it.
4. Options must have sources. A/B/C options must come from historical materials or be clearly labeled as "custom/user supplied" or "new suggestion requiring confirmation". Never invent a company entity, payment method, dispute forum, IP rule, or certificate rule as a historical default.
5. Company party options are dynamic by contract type. Do not show all known company entities in every questionnaire.
6. Never invent missing facts. Mark missing key facts as `[待确认：...]` in the draft and list them in the review report.
7. Draft and review as one workflow. After drafting, always produce a review report unless the user only asks for classification or questionnaire generation.
8. Scan-source clauses have lower confidence. C04 and C08 can guide structure, but specific wording from scan-derived material should be marked as needing verification when legally important.
9. Escalate red flags. If a matter involves business qualification, medical/clinical claims, human samples, genetic data, official certification, unclear IP transfer, or sensitive personal information, say it requires legal/business confirmation.
10. User-facing questionnaires should use historical project names, not source codes such as C01 or C08. Internal review reports may include source codes only when useful for traceability, but still pair them with project names.
11. Preserve the seven-file workflow when producing a full contract package: original request, one-shot questionnaire, filled answers, parsed facts/generation decision, contract draft, review report, and delivery/effectiveness note. If file writing is available, save all seven as Markdown files. If not, structure the response with the same seven sections.
12. After the seven Markdown files are complete, generate matching Word `.docx` files for all seven Markdown files when document conversion tools are available. Keep the Markdown files and add the Word files; do not replace the Markdown files. Report both Markdown and Word paths to the user.

## Resource Loading

Load only the resources needed for the current task:

- For classification: read `references/contract_type_router.md`.
- For party options: read `references/party_defaults.md`.
- For questionnaires: read `references/questionnaire_schema.md`.
- For clauses: read `references/clause_library.md`.
- For review: read `references/review_standards.md` and `references/legal_escalation_rules.md`.
- For historical traceability: read `references/historical_contract_map.md`.
- For drafting: read the matching file in `templates/`.

## Contract Types

Use these exact type codes:

- `T01` Research practice / personal research training agreement.
- `T02` Institutional customized training / project training agreement.
- `T03` Standard course sales agreement.
- `T04` Course development and teaching service contract.
- `T05` Expert labor service agreement.
- `T06` Cooperation proposal / project proposal.

If the request could be more than one type, present the likely type and the alternatives, then ask the user to choose or provide enough facts to route it.

## Workflow

### 1. Classify

Output:

```markdown
## 合同类型判断

判断结果：Txx ...
判断依据：...
参考历史项目：...
是否需要用户确认：是/否
```

### 2. Ask One-Shot Questionnaire

Generate a complete questionnaire for the selected type. Use this structure for each item:

```markdown
### Q编号. 字段名称

为什么需要：...
请你确认的信息：...
历史项目参考：写历史项目名称和场景，不直接写 C01/C08 等编号。
合同表达参考：给出一段接近正式合同条款的参考文本，说明如果用户采纳会怎样写进合同。
请选择或修改：
A. 采用上述合同表达参考。
B. 在上述基础上修改：请说明修改点。
C. 不采用，使用自定义表述：请直接提供业务规则或条款。
D. 暂不确定：合同中保留待确认项，审核报告列为风险。
```

Include `暂不确定` for material fields where uncertainty can be carried into the draft. For blocking fields such as party name, project name, amount, time, and service scope, explain that uncertainty will create a blocking issue in the review report.

Separate "历史项目参考" from "合同表达参考". The historical project reference explains the precedent and why the issue matters. The contract expression reference is a proposed clause for the current contract. Do not mix them.

### 3. Parse And Confirm

After the user answers, produce:

```markdown
## 已识别信息

| 字段 | 内容 | 来源/状态 |
|---|---|---|

## 待确认项

1. ...

## 生成判断

可以生成/建议先补充/不能生成可签版本，原因：...
```

If the user provided enough core facts, proceed to draft even if non-blocking items remain open. Mark uncertain content.

### 4. Draft

Use the relevant template. Keep contract text clean and formal. Use Markdown headings. Keep placeholders explicit with `[待确认：...]`.

For `T06`, produce a proposal, not a signature-ready contract.

### 5. Review

Always append or provide a separate review report:

```markdown
# 合同审核报告

## 总体结论

风险等级：低/中/高/阻断
是否建议直接签署：...

## 关键风险

| 编号 | 等级 | 位置 | 问题 | 建议 |
|---|---|---|---|---|

## 缺失或待确认信息

## 历史来源与偏离

## 建议替换条款

## 需要法务/业务确认事项
```

### 6. Save Or Report The Seven Files

For a full drafting workflow, preserve and report these artifacts:

1. `01_original_request.md` - the user's original business request.
2. `02_one_shot_questionnaire.md` - the questionnaire generated by the skill.
3. `03_filled_answers.md` - the user's answers or extracted answers.
4. `04_parse_and_generation_decision.md` - parsed facts, pending items, and whether drafting can proceed.
5. `05_generated_contract.md` - the contract or proposal draft.
6. `06_review_report.md` - the review report.
7. `07_delivery_note.md` - what each file means, residual risks, and recommended next action.

### 7. Convert The Seven Markdown Files To Word

After the seven Markdown files exist, create matching `.docx` files with the same base names:

1. `01_original_request.docx`
2. `02_one_shot_questionnaire.docx`
3. `03_filled_answers.docx`
4. `04_parse_and_generation_decision.docx`
5. `05_generated_contract.docx`
6. `06_review_report.docx`
7. `07_delivery_note.docx`

Use available document conversion tooling such as `pandoc` or a DOCX generation tool. Preserve both formats. If DOCX conversion is not available, clearly report that Markdown files were created but Word conversion could not be completed.

In the final response, list every Markdown and Word file path and explain each file's purpose in one sentence.

## Type-Specific Notes

- `T01`: Check student safety, insurance, minor status, personal information, withdrawal rules, research output ownership, confidentiality, and publicity authorization.
- `T02`: Check certificate disclaimer, training content review, accommodation/meal/travel responsibility, payment, invoice, IP ownership, and qualification boundary.
- `T03`: Check course seats/accounts, usage period, no transfer/copying of course materials, prepayment, invoice, IP/confidentiality, and anti-bribery attachment.
- `T04`: Check deliverables, acceptance, platform/data security, joint IP scope, payment milestones, and anti-bribery attachment.
- `T05`: Check natural person information, tax, invoice, account, recording/photo/portrait authorization, limited use, personal information disclosure, and no overbroad transfer.
- `T06`: Do not produce a signature contract unless the user asks to convert it. Include a section listing items that must later become contract clauses.

## Completion Standard

A good output must:

1. Correctly classify the task.
2. Use source-backed options only.
3. Present a complete one-shot questionnaire with historical project references and contract expression references when facts are missing.
4. Draft from the correct template when facts are sufficient.
5. Mark missing facts instead of inventing them.
6. Produce a review report with risk level, historical trace, missing fields, and legal/business escalation items.
7. Avoid treating scan-derived wording as legally verified text.
8. Preserve or clearly present the seven workflow artifacts for full contract drafting tasks.
9. Generate matching Word `.docx` files for the seven Markdown artifacts when file writing and conversion tools are available.
