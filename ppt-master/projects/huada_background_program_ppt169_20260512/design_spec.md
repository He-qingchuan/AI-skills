# 华大背景提升项目介绍 - Design Spec

## I. Project Information

| Item | Value |
| ---- | ----- |
| **Project Name** | 华大背景提升项目介绍 |
| **Canvas Format** | PPT 16:9 (1280×720) |
| **Page Count** | 8 |
| **Design Style** | General Versatile (通用多用途) |
| **Target Audience** | 中学生（初中/高中）、国际学校学生、渠道招生商、家长 |
| **Use Case** | 对外宣传、渠道推广、招生宣讲 |
| **Created Date** | 2026-05-12 |

---

## II. Canvas Specification

| Property | Value |
| -------- | ----- |
| **Format** | PPT 16:9 |
| **Dimensions** | 1280×720 |
| **viewBox** | `0 0 1280 720` |
| **Margins** | Left/Right 60px, Top/Bottom 50px |
| **Content Area** | 1160×620px |

---

## III. Visual Theme

### Theme Style

- **Style**: General Versatile（通用多用途）
- **Theme**: Light theme
- **Tone**: 科技感、专业性、创新性、生命科学

### Color Scheme

| Role | HEX | Purpose |
| ---- | --- | ------- |
| **Background** | `#FFFFFF` | 页面背景 |
| **Secondary bg** | `#F0F7FF` | 卡片背景、区域背景 |
| **Primary** | `#005BAC` | 主色调、科技蓝 |
| **Accent** | `#00A878` | 强调色、生命绿 |
| **Secondary accent** | `#7B2CBF` | 辅助强调、创新紫 |
| **Body text** | `#1A1A2E` | 主正文 |
| **Secondary text** | `#6B7280` | 辅助文字 |
| **Tertiary text** | `#9CA3AF` | 补充信息 |
| **Border/divider** | `#E5E7EB` | 分隔线 |

### Gradient Scheme

```xml
<!-- 标题渐变：从科技蓝到生命绿 -->
<linearGradient id="titleGradient" x1="0%" y1="0%" x2="100%" y2="0%">
  <stop offset="0%" stop-color="#005BAC"/>
  <stop offset="100%" stop-color="#00A878"/>
</linearGradient>

<!-- 装饰性背景渐变 -->
<radialGradient id="bgDecor" cx="80%" cy="20%" r="60%">
  <stop offset="0%" stop-color="#005BAC" stop-opacity="0.08"/>
  <stop offset="100%" stop-color="#005BAC" stop-opacity="0"/>
</radialGradient>
```

---

## IV. Typography System

### Font Plan

- **Typography direction**: Modern CJK Sans（现代中文无衬线）

| Role | Chinese | English | Fallback tail |
| ---- | ------- | ------- | ------------- |
| **Title** | `"Microsoft YaHei"` | `Arial` | `sans-serif` |
| **Body** | `"Microsoft YaHei", "PingFang SC"` | `Arial` | `sans-serif` |
| **Emphasis** | `"Microsoft YaHei"` | `Arial` | `sans-serif` |

**Per-role font stacks**:
- Title: `"Microsoft YaHei", Arial, sans-serif`
- Body: `"Microsoft YaHei", "PingFang SC", Arial, sans-serif`
- Emphasis: `"Microsoft YaHei", Arial, sans-serif`
- Code: `Consolas, "Courier New", monospace`

### Font Size Hierarchy

**Baseline**: Body font size = 18px

| Purpose | Ratio to body | Example @ body=18 | Weight |
| ------- | ------------- | ----------------- | ------ |
| Cover title | 3.5-4x | 63-72px | Bold |
| Chapter opener | 2-2.5x | 36-45px | Bold |
| Page title | 1.5-2x | 27-36px | Bold |
| Subtitle | 1.2-1.5x | 22-27px | SemiBold |
| **Body content** | **1x** | **18px** | Regular |
| Annotation | 0.7-0.85x | 13-15px | Regular |
| Page number | 0.5-0.65x | 9-12px | Regular |

---

## V. Layout Principles

### Page Structure

- **Header area**: 高度 80px，含页面标题
- **Content area**: 高度 520px，含主体内容
- **Footer area**: 高度 40px，含页码和机构名

### Layout Pattern Library

| Pattern | Used In |
| ------- | ------- |
| **Full-bleed + floating text** | Slide 01 (封面) |
| **Three-column cards** | Slide 03-06 (4大模块介绍) |
| **Asymmetric split (3:7)** | Slide 07 (为什么选择华大) |
| **Single column centered** | Slide 08 (招生通道/CTA) |

### Spacing Specification

| Element | Value |
| ------- | ----- |
| Safe margin from canvas edge | 60px |
| Content block gap | 32px |
| Card gap | 24px |
| Card padding | 24px |
| Card border radius | 12px |
| Icon-text gap | 12px |

---

## VI. Icon Usage Specification

### Source

- **Built-in icon library**: `chunk`（几何直线风格）
- **Usage method**: Placeholder format `{{icon:category/icon-name}}`

### Recommended Icon List

| Purpose | Icon Path | Page |
| ------- | --------- | ---- |
| 青少年科学家 | `chunk/rocket` | Slide 03 |
| 国际大科学计划 | `chunk/globe` | Slide 04 |
| 国际竞赛 | `chunk/trophy` | Slide 05 |
| 定制化科研 | `chunk/settings` | Slide 06 |
| 科研场景 | `chunk/flask` | Slide 02 |
| 认知跃迁 | `chunk/arrow-up` | Slide 02 |
| 实验室 | `chunk/building` | Slide 07 |
| 师资 | `chunk/users` | Slide 07 |
| 咨询/联系 | `chunk/mail` | Slide 08 |

---

## VII. Visualization Reference List

| Visualization Type | Reference Template | Used In | Purpose |
| ------------------ | ------------------ | ------- | ------- |
| Numbered steps | `templates/charts/numbered_steps.svg` | Slide 02 | 认知跃迁三步骤 |
| Feature cards | `templates/charts/feature_cards.svg` | Slide 03-06 | 4大模块特色展示 |
| Icon grid | `templates/charts/icon_grid.svg` | Slide 07 | 为什么选择华大 |

---

## VIII. Image Resource List

| Filename | Dimensions | Ratio | Purpose | Type | Status | Generation Description |
| -------- | --------- | ----- | ------- | ---- | ------ | --------------------- |
| cover_bg.png | 1280×720 | 1.78 | 封面背景 | Background | Pending | 科技感实验室环境，青少年学生在高端科研设备前探索，自然采光，现代风格，蓝色调为主 |
| module1_bg.png | 1280×720 | 1.78 | 模块1配图 | Illustration | Pending | 青少年穿着实验服操作科学仪器，显微镜，分子结构图，科技感插画风格 |
| module2_bg.png | 1280×720 | 1.78 | 模块2配图 | Illustration | Pending | 地球仪，卫星，国际合作场景，多元文化青少年团队，全球科学项目 |
| module3_bg.png | 1280×720 | 1.78 | 模块3配图 | Illustration | Pending | 竞赛领奖台，奖杯，国际科学竞赛奖牌，青少年获奖场景 |
| module4_bg.png | 1280×720 | 1.78 | 模块4配图 | Illustration | Pending | 一对一导师指导，定制化实验方案，个性化科研项目 |

---

## IX. Content Outline

### Part 1: 封面

#### Slide 01 - 封面 (Cover)
- **Layout**: Full-bleed + floating text
- **Title**: 华大背景提升项目
- **Subtitle**: 进入真实科研场景 · 完成认知跃迁
- **Info**: 华大教育中心 | 中学生科研能力培养
- **Visualization**: None
- **page_rhythm**: breathing

---

### Part 2: 项目概述

#### Slide 02 - 认知跃迁三步曲 (Overview)
- **Layout**: Center-radiating / numbered steps
- **Title**: 在解决真实科学问题中完成认知跃迁
- **Content**:
  1. **进入真实科研场景** — 走进华大高端实验室，使用真实科研设备
  2. **参与科学问题解决** — 在导师带领下参与真实科研课题
  3. **完成认知跃迁** — 从知识学习者转变为问题解决者
- **Visualization**: Numbered steps (3步流程)
- **page_rhythm**: breathing

---

### Part 3: 四大核心模块

#### Slide 03 - 模块一：青少年科学家实战计划
- **Layout**: Three-column cards (with icon + title + description)
- **Title**: 青少年科学家实战计划
- **Content**:
  - 🔬 **实战科研经验** — 独立完成实验操作，获得真实科研数据
  - 🎯 **问题解决能力** — 面对开放性问题，学习系统性解决方法
  - 📊 **科研成果输出** — 完成课题报告，提升学术写作能力
- **Visualization**: Feature cards (3 cards)
- **page_rhythm**: dense

#### Slide 04 - 模块二：国际大科学计划青少年项目
- **Layout**: Three-column cards
- **Title**: 国际大科学计划青少年项目
- **Content**:
  - 🌍 **全球视野** — 参与国际级科研合作项目
  - 🤝 **跨文化交流** — 与全球青少年科学家共同探索
  - 🧬 **前沿课题** — 接触生命科学、环境科学等前沿领域
- **Visualization**: Feature cards (3 cards)
- **page_rhythm**: dense

#### Slide 05 - 模块三：国际竞赛
- **Layout**: Three-column cards
- **Title**: 国际竞赛
- **Content**:
  - 🏆 **国际认可** — 参加iGEM等国际顶级科学竞赛
  - 💡 **创新思维** — 培养独立思考与创新能力
  - 📜 **权威认证** — 获得国际认可的竞赛证书与奖项
- **Visualization**: Feature cards (3 cards)
- **page_rhythm**: dense

#### Slide 06 - 模块四：定制化科研项目
- **Layout**: Three-column cards
- **Title**: 定制化科研项目
- **Content**:
  - 🎓 **一对一导师制** — 华大顶级科学家亲自指导
  - 🔍 **个性化课题** — 根据兴趣与目标定制科研方向
  - 📝 **完整学术成果** — 输出高质量学术论文或研究报告
- **Visualization**: Feature cards (3 cards)
- **page_rhythm**: dense

---

### Part 4: 为什么选择华大

#### Slide 07 - 为什么选择华大
- **Layout**: Asymmetric split (3:7) — 左侧图标网格，右侧文字
- **Title**: 为什么选择华大
- **Content**:
  - 🏢 **顶级科研平台** — 华大基因全球领先的科研设施与技术平台
  - 👨‍🔬 **顶尖师资团队** — 来自华大的资深科学家与研究员
  - 🎓 **升学竞争力** — 帮助学生提升背景，增强国际名校申请优势
  - 🌐 **国际认可度** — 项目与成果获国际权威机构认证
- **Visualization**: Icon grid (4 items)
- **page_rhythm**: dense

---

### Part 5: 招生通道

#### Slide 08 - 开启你的科研之旅 (CTA)
- **Layout**: Single column centered
- **Title**: 开启你的科研之旅
- **Subtitle**: 让每一个充满好奇心的年轻人，找到属于自己的科学答案
- **Content**:
  - 📩 **立即咨询** — 联系华大教育中心，了解更多项目详情
  - 🌟 **适合人群** — 初中生、高中生、国际学校学生
  - 📍 **项目地点** — 深圳华大基因总部
- **Visualization**: None
- **page_rhythm**: breathing

---

## X. Speaker Notes Requirements

- **File naming**: Match SVG names (`01_cover.md`, `02_overview.md`, etc.)
- **Content includes**: Script key points, timing cues, transition phrases
- **Notes style**: 正式演讲风格，适合渠道招生宣讲场景
- **Total duration**: 约15-20分钟

---

## XI. Technical Constraints Reminder

### SVG Generation Must Follow:

1. viewBox: `0 0 1280 720`
2. Background uses `<rect>` elements
3. Text wrapping uses `<tspan>` (`<foreignObject>` FORBIDDEN)
4. Transparency uses `fill-opacity` / `stroke-opacity`; `rgba()` FORBIDDEN
5. FORBIDDEN: `mask`, `<style>`, `class`, `foreignObject`
6. FORBIDDEN: `textPath`, `animate*`, `script`
7. `marker-start` / `marker-end` conditionally allowed
8. `clipPath` conditionally allowed only on `<image>` elements

### PPT Compatibility Rules:

- `<g opacity="...">` FORBIDDEN
- Image transparency uses overlay mask layer
- Inline styles only; external CSS and `@font-face` FORBIDDEN
