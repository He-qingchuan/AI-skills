# Historical Contract Map

Use this file to trace every default option, clause variant, and risk rule to the historical Markdown corpus.

User-facing questionnaires should refer to historical projects by name, not by ID. Use IDs internally for traceability and review.

## User-Facing Historical Project Names

| Internal ID | User-facing name | Short description for questionnaires |
|---|---|---|
| C01 | 科研实践协议 | 个人科研培训/科研实践场景，包含学员管理、安全、保密、成果归属、退出规则等 |
| C02 | 高通量测序技术应用与实践教学项目培训协议 | 机构委托培训场景，包含培训服务、证书免责声明、付款开票、授课内容审查、教材知识产权等 |
| C03 | 康复大学智能生信分析特种兵式集训项目培训协议 | 定制集训场景，包含住宿协助、费用明细、宣传拍摄、证书免责声明、培训材料知识产权等 |
| C04 | 哈医大特种兵式集训定制培训协议 | 多期线下定制培训场景，包含每期培训、食宿交通自理、付款期限、乙方所在地法院等；扫描来源需复核 |
| C05 | 单细胞组学专题研修班合作方案 | 合作方案场景，包含合作目标、招生宣传、双方分工、费用结算、实施流程等 |
| C06 | 广东省临床医学学会学术活动劳务服务协议 | 专家劳务场景，包含讲课/主持/讨论、劳务报酬、税费、录制摄影、个人信息披露等 |
| C07 | 定制化课程销售协议 | 标准课程销售场景，包含课程名额、预付款、课程资料保密、深圳仲裁、廉洁条款等 |
| C08 | 智能生物计算精品课程开发与教学服务项目 | 课程开发与教学服务场景，包含教学方案、专家团队、教学平台、云平台、联合知识产权、深圳仲裁、廉洁条款等；扫描来源需复核 |

## Source Confidence

| ID | Source | Confidence | Use |
|---|---|---|---|
| C01 | 科研实践协议 | High | Research practice, student training, prepayment, safety, confidentiality, withdrawal, publicity |
| C02 | 高通量测序教学项目培训协议 | High | Institutional training, legal/finance review comments, certificate disclaimer, payment after invoice, qualification boundary |
| C03 | 康复大学智能生信集训培训协议 | High | Institutional customized training, accommodation advance, fee schedule, promotion/photo, certificate disclaimer |
| C04 | 哈医大特种兵式集训定制培训协议 | Medium | Multi-session training, 20 workday payment, court at service provider location, course schedule structure |
| C05 | 合作方案 | High for proposal, not contract | Cooperation proposal, project design, roles, enrollment, revenue/cost/settlement, implementation flow |
| C06 | 学术活动劳务服务协议 | High | Expert labor, tax withholding, recording/photo/portrait, personal information disclosure |
| C07 | 定制化课程销售协议 | High | Course sales, prepayment, course seats, course materials confidentiality, Shenzhen Arbitration, anti-bribery |
| C08 | 智能生物计算课程开发与教学服务采购合同 | Medium | Course development, teaching platform, joint IP, Shenzhen Arbitration, anti-bribery; scan-derived wording needs verification |

## Known Company Entities

| Entity | Historical source | Role seen in source | Use rule |
|---|---|---|---|
| 深圳市华大教育中心 | C01 as party; C02/C03/C04/C08 as service provider/payee; C05 as cooperation party | Training/service provider or research training party | Default for T01/T02/T06 and service-provider side of T04 when appropriate |
| 深圳市华大基因学院 | C07 as seller/payee; C05 in staff description | Course seller in C07 | Default only for T03, or if user explicitly selects it |
| 深圳华大生命科学研究院 | C08 as principal/purchaser; C05 in staff description | Principal/purchaser in C08 | Use only when company is purchaser/principal; scan-source confirmation required |

Do not display all entities in every questionnaire. Use `party_defaults.md`.

## Clause Trace Highlights

- C01: 5-workday prepayment, research training schedule, student/personnel management, safety/insurance attention, five-year confidentiality, research output/IP allocation, withdrawal liquidated damages, publicity authorization.
- C02: Training service content, qualification-boundary legal comment, certificate disclaimer, payment after invoice within 60 workdays, invoice compliance, content ideology review, confidentiality, teaching materials IP retained by service provider, court at principal location.
- C03: Customized training, 58 participants, accommodation advance, 60-workday payment, fee table, publicity/photo cost, certificate disclaimer, teaching materials IP retained by service provider.
- C04: Multi-session customized training, 10 days/80 hours each session, RMB 80,000 per session, payment within 20 workdays after invoice, court at service provider location, scan-source caution.
- C05: Proposal structure, cooperation objectives, target trainees, online/offline format, price tiers, joint certificate, roles, revenue/cost/settlement, enrollment promotion, implementation milestones.
- C06: Expert service role, tax-after amount, labor invoice, tax filing/payment, recording/photo authorization for limited purposes, personal information disclosure with minimization, 14-workday absence notice, court at principal location.
- C07: Course sales, four seats, prepayment, invoice after receipt, course material confidentiality, Shenzhen Arbitration, anti-bribery attachment.
- C08: Course development and teaching service, platform setup, 1800 learners, service period, RMB 476,200, joint IP, Shenzhen Arbitration, anti-bribery attachment, scan-source caution.
