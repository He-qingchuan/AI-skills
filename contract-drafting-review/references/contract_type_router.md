# Contract Type Router

Classify before drafting. If classification is uncertain, ask the user to choose from the candidate types.

## Type Rules

| Type | Use when the user says | Historical references | Never confuse with |
|---|---|---|---|
| T01 Research practice / personal research training | 科研实践, 个人科研培训, 学生实践, 训练营个人报名, 科研实操 | C01 | Institutional project training when a school/company is commissioning a cohort |
| T02 Institutional customized training / project training | 定制培训, 项目培训, 特种兵式集训, 委托培训, 学校/医院/企业委托培训 | C02, C03, C04 | Course development with deliverables and acceptance |
| T03 Standard course sales | 购买课程, 课程名额, 账号, 课程销售, 线上课程, 课程包 | C07 | Customized training that includes implementation services |
| T04 Course development and teaching service | 课程开发, 精品课程, 教学服务, 平台搭建, 交付物, 采购合同 | C08 | Normal training delivery |
| T05 Expert labor service | 专家, 劳务, 讲课, 主持, 讨论, 录制, 个人收款 | C06 | Institution-to-institution teaching service |
| T06 Cooperation proposal | 合作方案, 项目方案, 建议书, 实施方案, 还没签合同 | C05 | Signature-ready agreement |

## Classification Output

Always include:

- Type code and name.
- Why this type was selected.
- Historical materials to use.
- Any plausible alternatives.
- Whether the user must confirm before drafting.

## Ambiguity Rules

- If the request includes both "方案" and "合同", ask whether the user wants a proposal, a contract, or both.
- If the request includes "课程开发" and "培训", choose T04 if there are deliverables, platform setup, acceptance, or content development obligations.
- If a natural person is the payee/service provider, choose T05 even if the event is a training activity.
- If the user asks to "照某个历史合同", classify by that source ID but still verify whether the current facts match that type.
