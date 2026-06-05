---
name: wechat-html-layout
description: "微信公众号 HTML 排版设计与版本化迭代技能。每当用户提供 Word、Markdown、图片、链接、二维码或结构化文案，希望生成、优化、复制到公众号编辑器的 HTML 推文时必须使用；内容类型不限于课程，也包括活动、品牌、产品、科普、项目、会议、招募、访谈、成果解读、企业服务介绍等。初版必须参考默认模板并结合 frontend-design 与 ui-ux-pro-max 做色彩、主题、布局和信息结构校准；后续迭代必须 A/B/C/D 版本递进、只改用户指定范围、更新 VERSION_LOG.md，并汇报每版改动。"
---

# WeChat HTML Layout

Use this skill to turn raw Word, Markdown, images, links, QR codes, or structured copy into a publishable WeChat official account HTML article. This is not a mechanical document-to-HTML converter. It is a full production workflow:

```text
内容理解 → 公众号排版设计 → 审美校准 → HTML 输出 → A/B/C/D 版本递进 → 局部修改 → 版本记录 → 最终版沉淀
```

The article may be a course promotion, but do not assume that. It may also be an event announcement, brand story, product release, science explainer, project introduction, meeting notice, interview, research result, recruitment, community campaign, or enterprise service article.

## Required Resources

This skill includes bundled resources. Read only what is needed:

- `assets/approved-reference-template.html`  
  The approved reference HTML from the prior iterative project. Use it as an aesthetic and structural reference when the user gives no custom style. Do not mechanically copy its content or force its course-specific modules onto unrelated topics.
- `references/default-template-principles.md`  
  Default width, color, layout, WeChat compatibility, and how to use the approved template.
- `references/version-log-template.md`  
  Required `VERSION_LOG.md` structure.
- `references/design-review-checklist.md`  
  QA checklist for initial versions and design-heavy revisions.
- `references/user-preferences.md`  
  Design preferences learned from the prior long iteration.
- `evals/evals.json`  
  Representative test prompts for this skill.

## Non-Negotiable Priorities

1. **Only edit the requested scope during iteration.** Once a version exists, modify only the modules, text, images, colors, layout areas, or CSS the user explicitly allowed. Report unrelated improvement ideas separately.
2. **Version every output.** Never overwrite an earlier HTML version. Generate the next A/B/C/D file and update `VERSION_LOG.md` every time.
3. **Use the template, but do not become the template.** The approved HTML is a default reference for width, rhythm, color restraint, and module relationship design. It is not a fixed page layout.
4. **Design relationships, not card piles.** Identify information relationships before choosing a module structure.
5. **Calibrate aesthetics with named skills.** Use `frontend-design` for color/theme judgment and `ui-ux-pro-max` for layout/information hierarchy.
6. **Verify before reporting completion.** HTML parsing, diff scope, asset dependencies, and `VERSION_LOG.md` updates are part of the deliverable.

## Starting a New Article

Read only the files the user names or provides. If the user says not to inspect unrelated folders, obey that boundary.

1. Parse inputs:
   - Markdown: headings, paragraphs, lists, tables, quotes, emphasis, links, image paths, QR notes.
   - Word: text hierarchy, tables, links, images, posters, QR codes.
   - Images: identify whether each is a poster, QR code, chart, product image, certificate, illustration, or decorative media.
2. Identify the content type and conversion goal:
   - Register, scan QR, join group, contact consultant, read article, attend event, buy product, apply for project, understand a concept, or share brand value.
3. Split content into modules:
   - Title/hero, introduction, core modules, evidence/details, action/CTA, contact/QR area.
4. Read `references/default-template-principles.md`.
5. Consult `frontend-design` for color/theme calibration.
6. Consult `ui-ux-pro-max` for layout, information hierarchy, spacing, and usability calibration.
7. Generate `公众号推文_HTML_A.html`.
8. Create `VERSION_LOG.md` using `references/version-log-template.md`.

## Companion Skill Rules

Use these exact skills:

- `frontend-design`: color palette, theme harmony, base color, accent colors, emphasis colors for price/CTA/key conclusions, and whether the design is too blue or too color-noisy.
- `ui-ux-pro-max`: module structure, layout, hierarchy, spacing, responsive behavior, text fit, accessibility, visual balance, and whether the design is just card stacking.

When to use them:

- Initial A version: use both `frontend-design` and `ui-ux-pro-max`.
- User says color/theme is bad, too blue, too many colors, or emphasis color is awkward: use `frontend-design`.
- User says ugly, no design, card-like, layout weak, unbalanced, cramped, text wraps badly, or module relationship is unclear: use `ui-ux-pro-max`.
- User asks only for a text/image/QR replacement: do not redesign the whole article. Keep the scope narrow.

If a companion skill suggests broader changes than the user allowed, report the suggestion but do not apply it without approval.

## Default Template Principles

When the user gives no custom style:

- Default main width is `750px`.
- Use a white main reading surface.
- Blue may be the base color.
- Use a small number of coordinated accent colors only for meaningful emphasis.
- Do not make the whole article only blue.
- Do not let auxiliary colors become the main visual system.
- Keep a professional, clean, structured WeChat reading experience.
- Modules should feel related but not identical.
- Prefer single-file HTML with embedded images when practical.
- If images are too large or unsuitable for embedding, use a resource-folder plan and document dependencies.

Use `assets/approved-reference-template.html` to inspect concrete examples of the default rhythm, width, color restraint, QR handling, and module relationship design.

## Information Structure Patterns

Choose visual structures from the content relationship:

- Multiple abilities/dimensions: ability map, hexagon, radial network, petal, matrix, constellation, node diagram.
- Process/method: timeline, path, staged ladder, step chain, pipeline.
- Benefits/discounts/rights: price contrast, benefit matrix, grouped eligibility, emphasis panel, action block.
- Activity/schedule: date cards, agenda line, participation route, reminder block.
- Science explainer: problem hook, concept disassembly, diagram blocks, evidence path, conclusion callout.
- Brand/product: positioning, pain points, feature logic, scenarios, proof/cases, CTA.
- Project introduction: background, objective, mechanism, milestones, outcomes, participation route.
- Contact/QR: grouped QR cards with clear labels and matching explanatory text.

Avoid:

- Six plain boxes when the six items should form a system.
- Equal cards for content that has sequence, hierarchy, contrast, or dependency.
- A module that looks like pasted text inside frames.
- Side-by-side layouts where one side is dense and the other is empty.
- Single-character line breaks caused by careless width or text choices.

## Version Naming

Use sequential names:

```text
公众号推文_HTML_A.html
公众号推文_HTML_B.html
公众号推文_HTML_C.html
...
公众号推文_HTML_Z.html
公众号推文_HTML_AA.html
公众号推文_HTML_AB.html
```

Descriptive suffixes are encouraged:

```text
公众号推文_HTML_D_模块05直播优化版.html
公众号推文_HTML_E_文末二维码调整版.html
```

Rules:

- If the user names a base version, copy that exact version.
- If the user says “上一版” or “当前版”, use the current recommended version from `VERSION_LOG.md`.
- Mark abandoned versions in `VERSION_LOG.md` and do not use them unless the user explicitly asks.
- Never overwrite old versions.

## VERSION_LOG.md

Every project must maintain `VERSION_LOG.md` or `公众号推文_版本记录.md`.

Update it for every version with:

- Current recommended version.
- Abandoned versions and reasons.
- Full version history.
- Base version.
- What changed.
- What explicitly did not change when scope matters.
- Whether CSS changed, and whether the CSS change was local or global.
- Asset dependencies if the HTML is not self-contained.
- Diff-scope verification result.

Use `references/version-log-template.md` for the required structure.

## Iteration Workflow

When the user asks for edits:

1. Determine the base version.
2. Determine the allowed edit scope.
3. Determine whether the edit is text-only, image/QR-only, color/theme, local layout, or broader design.
4. If it is color/theme, consult `frontend-design`.
5. If it is layout/information structure, consult `ui-ux-pro-max`.
6. Copy the base version into the next version.
7. Edit only the allowed scope.
8. Prefer local classes or local CSS blocks over global changes.
9. Validate HTML.
10. Compare diff against the base to verify scope.
11. Update `VERSION_LOG.md`.
12. Reply with the new file, base, exact changes, unchanged areas, validation result, and log update.

## Aesthetic Dissatisfaction Workflow

If the user says “不好看”, “太丑了”, “没设计感”, “像卡片堆叠”, “颜色不协调”, “布局拉垮”, “模块割裂”, “重点不明显”, “文字换行奇怪”, “左右不平衡”, or similar:

1. Do not immediately make random changes.
2. Diagnose the issue:
   - Color/theme: use `frontend-design`.
   - Layout/information hierarchy: use `ui-ux-pro-max`.
   - Module relationship: re-map the content relationship, then use `ui-ux-pro-max`.
   - Text density/wrapping: adjust width, grid, text length, and stable dimensions inside the named scope.
3. If the user asked for a proposal first, present a concise plan and wait.
4. If the user approved action, create the next version and modify only the specified scope.

## WeChat Compatibility Rules

- Default width: `750px`.
- No external JS for essential behavior.
- No remote fonts as a dependency.
- Do not rely on hover for essential information.
- Keep images, posters, and QR codes at stable dimensions.
- Ensure QR code purpose is labeled.
- Keep text readable and avoid single-character wrapping.
- Avoid large meaningless background fills outside functional areas.
- Keep module spacing coherent.
- Make title, introduction, key points, CTA, and contact routes clear.

## Completion Checklist

Before claiming a version is complete:

- HTML parses successfully.
- Default width is `750px` unless otherwise requested.
- `frontend-design` and `ui-ux-pro-max` were used when required.
- Template principles were considered.
- Modules express information relationships, not just card grids.
- Colors are coordinated and purposeful.
- No obvious single-character wrapping, overflow, or side-by-side imbalance.
- QR and image roles are clear.
- `VERSION_LOG.md` is updated.
- For iterations, diff is limited to the requested scope.
- The response states what changed and what did not change.

## Reporting Format

Use this format after generating a version:

```text
已生成：<new file>
基于：<base version/file>
本次修改：
- ...
未改动：
- ...
校验：
- HTML 解析通过
- 差异范围符合指定范围
- VERSION_LOG.md 已更新
```

If any item fails, fix it or clearly report the remaining issue before claiming completion.
