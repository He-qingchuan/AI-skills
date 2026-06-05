# Questionnaire Schema

Questionnaires must be one-shot, detailed, source-aware, and useful to non-specialist business users. They should help users understand how their answers will become contract language.

## Standard Question Block

```markdown
### Q编号. 字段名称

为什么需要：说明该字段影响什么风险、条款或履行。

请你确认的信息：
- 列出用户需要确认的具体业务事实。
- 对非专业用户使用业务语言，不要求用户自己组织法律语言。

历史项目参考：
- 面向用户时写历史项目名称，不写 C01/C08 等内部编号。
- 只说明历史项目的场景、处理思路、为什么本问题需要确认。
- 不把历史项目参考写成当前合同条款。

合同表达参考：
> 给一段接近正式合同条款的参考表达，让用户看到如果采纳该安排，合同里大概会如何写。
> 使用【】标出可替换信息，例如【账号开通、学习管理、考试测评】。
> 示例必须合乎合同语言，不能像普通聊天填空。

请选择或修改：
A. 采用上述合同表达参考。
B. 在上述基础上修改：请说明需要修改哪些词、范围、期限、责任或例外。
C. 不采用，使用自定义表述：请直接提供业务规则或条款。
D. 暂不确定：合同中保留待确认项，审核报告列为风险。
```

## User-Facing Source Names

Do not show source codes such as C01, C02, or C08 in questionnaires. Use project names:

- 科研实践协议
- 高通量测序技术应用与实践教学项目培训协议
- 康复大学智能生信分析特种兵式集训项目培训协议
- 哈医大特种兵式集训定制培训协议
- 单细胞组学专题研修班合作方案
- 广东省临床医学学会学术活动劳务服务协议
- 定制化课程销售协议
- 智能生物计算精品课程开发与教学服务项目

Internal files may keep C01-C08 for traceability, but user-facing questionnaires should use the names above.

## Universal Fields

Use these for all contract types unless irrelevant:

1. Our signing party, using `party_defaults.md`.
2. Counterparty legal information.
3. Project/document name.
4. Business background and purpose.
5. Service or cooperation scope.
6. Time period and location.
7. Fees, payment, invoice, and tax.
8. Deliverables or completion evidence.
9. Intellectual property.
10. Confidentiality and data/personal information.
11. Publicity, recording, portrait, logo, and brand use.
12. Safety, insurance, accommodation, meals, and travel where relevant.
13. Breach, termination, and liability cap.
14. Dispute resolution.
15. Notices and delivery.
16. Attachments.

## Key Question Examples

### Intellectual Property Example

Use this pattern for course development, customized training, or course sales:

```markdown
### Q. 知识产权归属与使用范围

为什么需要：课程开发、培训服务和科研实践可能同时涉及本项目新成果和我方既有资源。如果不区分，容易把我方原有课件、课程体系、平台、工具或历史课程资源错误让渡给对方。

请你确认的信息：
- 本项目会产生哪些新成果，例如课程大纲、教学方案、课件、题库、讲义、视频、平台配置、总结报告、宣传物料。
- 我方是否会使用既有课程体系、课件模板、云平台、分析工具、历史课程资料或通用教学方法。
- 新成果是归我方、归对方、双方共同使用、双方共同所有，还是仅授权对方在本项目中使用。
- 是否允许对方用于本项目之外，例如内部培训、公开宣传、再次授课、商业化销售或授权第三方。

历史项目参考：
在《高通量测序技术应用与实践教学项目培训协议》和《康复大学智能生信分析特种兵式集训项目培训协议》中，培训教材、讲义、电子文件、音像制品等智力成果通常归服务方所有，对方只能在本项目教学目的范围内使用。
在《智能生物计算精品课程开发与教学服务项目》中，项目实施过程中涉及的知识产权采用双方共同所有或共同使用的思路，但该历史项目没有进一步细化商业化、转授权、二次开发和背景知识产权保留规则。因此，课程开发类合同需要额外写清“新成果”和“我方已有资源”的边界。

合同表达参考：
> 本项目实施过程中新形成的【教学方案、课程大纲、考试题库、教学总结报告及经双方确认的项目定制宣传物料】，双方可在【本项目实施及双方合作宣传范围】内共同使用。乙方在本合同签署前已拥有或独立形成的【既有课程体系、课件模板、平台系统、云分析工具、历史课程资源、通用教学方法、底层技术】及相关知识产权，仍归乙方或相应权利人所有，甲方不得因本合同取得前述背景知识产权的所有权。任何一方拟将本项目新形成成果用于本项目之外的【商业化、转授权第三方、二次开发或公开出版发行】的，应事先取得另一方书面同意，并另行约定收益分配、署名和使用范围。

请选择或修改：
A. 采用上述合同表达参考。
B. 在上述基础上修改：请说明新成果范围、使用范围、是否允许商业化或授权第三方等。
C. 不采用，使用自定义知识产权安排。
D. 暂不确定。
```

### Data And Platform Example

```markdown
### Q. 数据安全与平台账号

为什么需要：线上平台、考试测评、云平台实操会涉及学员信息、账号、学习记录、考试结果和云平台操作数据。如果不写清处理范围、使用目的和保存期限，后续会产生个人信息和数据安全风险。

请你确认的信息：
- 是否收集学员姓名、手机号、邮箱、所属单位、学号、学习记录、考试结果。
- 谁负责取得学员授权。
- 数据用于账号开通、学习管理、考试测评、云平台实操、项目总结中的哪些目的。
- 是否涉及真实临床诊疗数据、人体样本数据、可识别遗传数据或其他敏感个人信息。
- 项目结束后保存多久，删除还是匿名化。

历史项目参考：
在《智能生物计算精品课程开发与教学服务项目》中，服务内容包含教学平台搭建、考试平台配置、云计算平台实操环境等内容。该类项目通常会涉及学员信息收集、账号开通、学习记录、考试结果、云平台操作数据等，因此合同中需要单独约定信息使用目的、处理范围、保存期限和保密义务。

合同表达参考：
> 甲方负责收集并合法提供本项目实施所需的学员信息，包括但不限于【学员姓名、手机号、邮箱、所属单位、学习记录、考试结果】。乙方仅为【账号开通、学习管理、考试测评、云平台实操、项目总结】之目的处理前述信息。未经甲方及相关权利人书面同意，乙方不得将前述信息用于本合同目的之外的用途。项目所使用数据应为【公开示例数据或经脱敏处理的教学数据】，不涉及【真实临床诊疗数据、人体样本数据或可识别个人遗传信息】。项目结束后，乙方应在【项目结束后 12 个月内】删除或匿名化处理不再需要保留的个人信息，法律法规或双方另有书面约定的除外。

请选择或修改：
A. 采用上述合同表达参考。
B. 在上述基础上修改：请说明信息范围、用途、数据类型、保存期限或删除方式。
C. 不采用，使用自定义数据安全安排。
D. 暂不确定。
```

## Type-Specific Fields

### T01

Ask about participant identity, minor status, guardian consent, training topic, safety/insurance, withdrawal/refund, research output ownership, personal information, and publicity authorization. For safety, IP, personal information, withdrawal, and publicity, include contract expression references.

### T02

Ask about training audience, number of learners, training mode, course schedule, service package, accommodation/meals/travel, certificate disclaimer, content review, fee details, invoice, payment, acceptance, publicity, IP, and qualification boundary. For payment, certificate disclaimer, IP, publicity, accommodation/safety, and dispute resolution, include contract expression references.

### T03

Ask about course package, seat/account count, activation method, validity period, transfer/substitution rules, prepayment, invoice, course material use limits, confidentiality, dispute forum, and anti-bribery attachment. For course use limits, IP/confidentiality, payment, and dispute resolution, include contract expression references.

### T04

Ask about principal/service provider role, deliverables, acceptance criteria, platform/data scope, service period, payment node, invoice, joint IP scope, brand/publicity, confidentiality, breach, and anti-bribery. For deliverables/acceptance, payment, IP, data/platform, certificates, publicity/recording, dispute resolution, and anti-bribery, include contract expression references.

### T05

Ask about expert identity, role, event, time/place, labor fee tax basis, invoice, withholding, bank account, recording/photo/portrait authorization, personal information disclosure, absence notice, and dispute forum. For recording/portrait, personal information, tax/payment, and absence notice, include contract expression references.

### T06

Ask about cooperation background, objectives, target audience, course/product design, pricing, role division, revenue/cost/settlement, enrollment promotion, implementation milestones, quality control, and items to later convert into contract clauses. Since T06 is not a signature-ready contract, label examples as "方案表达参考" and separately list "后续转合同条款".
