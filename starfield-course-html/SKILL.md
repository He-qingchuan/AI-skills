---
name: starfield-course-html
description: "从 Markdown 或 Word 逐字稿/课程资料生成星空动态 HTML 课程课件，并导出为 MP4。每当用户要把课程讲稿、逐字稿、Word 文档、Markdown、图片素材转成可自动播放的 16:9 HTML 幻灯片、带分段语音和小火车进度条的视频课件时，必须使用此技能。"
---

# 星空动态 HTML 课程课件

## 目标

将用户提供的课程资料转换成一套可本地播放、可自动导出 MP4 的 HTML 课程课件。所有输入先归一化为标准 MD 母稿，再基于标准 MD 生成 HTML 幻灯片、分段语音、动效和 MP4。课件默认复用本技能内置的星空动态背景、华大教育 Logo、小火车进度条、透明虚空视觉风格和全局时间轴导出方案。课程内容可以变化，母版结构和导出机制保持稳定。

## 先确认

开始前先确认背景方案，并提供默认模板预览文件位置：

`assets/template/starfield-course-template.html`

背景选择应按三类处理：

- 默认星空背景：用户接受后直接继续制作课程。
- 内置候选主题：向用户展示 `assets/background-themes/index.html`，让用户在 5 个候选主题中选择；选中后只替换背景层，不改播放器母版。
- 自定义主题：用户不选默认背景和候选主题时，按 `references/custom-background-rules.md` 先做场景设计和审美确认，再实现背景。

内置候选主题位于 `assets/background-themes/`：

- `morning-mist-lecture`：晨雾讲堂，低饱和暖晨光、江面、远山、阁楼剪影和横向慢雾。
- `still-water-deep-space`：静水深海，深水光柱、折射水纹、透明水母、上浮气泡和慢海流。
- `glass-academy`：玻璃书院，讲堂拱廊、远处书架、半透明书页和知识光线。
- `ink-cyan-flow`：墨韵流光，暗宣纸、远山、墨痕晕染、纸纹、细金线和淡印记。
- `aurora-data-field`：极光数据穹顶，极光帷幕、曲面数据穹顶、低密度节点和序列碎片。

无论选择哪一类背景，都保持主 HTML、Logo、小火车进度条、课程播放逻辑和导出逻辑稳定。重新设计背景时使用 `/frontend-design` 和 `/ui-ux-pro-max` 协助审美、布局、颜色判断；只修改用户不满意的点，已经满意的部分不要重做。自定义背景必须继续实现 `window.__backgroundExport.seek(time)`，并在导出模式下按绝对时间 `time` 计算画面，不能依赖真实浏览器时间。

## 输入

支持以下输入：

- 标准 MD 母稿。
- 普通 Markdown 逐字稿、课程大纲或资料汇编。
- Word 文档 `.docx`，包括标题、正文、图片、链接、表格等。
- 文章、新闻稿、教案、课程大纲、PPT 文稿、资料汇编。
- 图片素材文件夹。
- 已有音频，或需要用 MMX 合成的逐字稿。
- 用户提供的课程主题、课时名、讲课风格、目标听众。

所有输入必须先归一化为标准 MD 母稿。标准 MD 母稿规则见 `references/standard-md-manuscript-rules.md`。

Word 输入优先转换为中间 Markdown，再整理成标准 MD 母稿。需要时使用 `scripts/docx_to_markdown.py` 提取文本和图片，图片必须落到本地素材目录并在标准 MD 中使用相对路径引用。

如果输入不是已经符合标准 MD 的材料，而是教案、文章、新闻稿、课程材料、PPT 大纲或混合资料，先按 `references/source-material-to-script-rules.md` 生成标准 MD 母稿草案并让用户确认；结构和讲稿策略确认后，才进入 HTML 制作。

## 固定母版

默认母版来自：

- `assets/template/starfield-course-template.html`
- `assets/template/assets/background.html`
- `assets/template/assets/vendor/three.min.js`
- `assets/template/assets/华大logo1.png`
- `scripts/render_lesson_video_timeline.py`

除非用户明确要求，不要替换 Logo、进度条、小火车、默认背景、整体视觉风格、自动播放逻辑和导出逻辑。生成新课程时以 `starfield-course-template.html` 为源码母版，替换课程内容层；不要从空白 HTML 重新写一个“相似版本”。

如果用户选择内置候选主题，从 `assets/background-themes/<theme-slug>/background.html` 复制为课程输出目录的 `assets/background.html`。这一步只改变背景 iframe 加载的背景文件；课程外壳、Logo、小火车、背景音乐、分段语音、导出脚本和时间轴逻辑仍沿用默认母版。

母版不可变规则见 `references/template-invariant-rules.md`。

自定义背景主题规则见 `references/custom-background-rules.md`。

标准 MD 母稿规则见 `references/standard-md-manuscript-rules.md`。

## 内容设计原则

把讲稿拆成适合讲课的 16:9 页面，而不是把文字机械铺满。

- 设计页面前，先参考默认模板的标题、色彩、光感、透明度和构图语言；同时使用 `/frontend-design` 与 `/ui-ux-pro-max` 的设计判断来校准审美、布局和可读性。
- 标题页要有视觉重心，避免空。
- 章节标题可以直接漂浮在星空中，不一定加蒙版。
- 情景题、选择题、对比项、模块组可以使用高透明小框、线条、节点、轨道、轻微发光进行区分。
- 流程、案例推演和因果链必须设计成真正的流程图：节点、方向、连接线、流光或路径关系要清楚，不要只堆几个方块。
- 小模块可以轻微上下左右漂浮，像悬浮气泡；幅度克制，不要抢正文。
- 重点文字可用青绿、蓝绿、柔金或细腻渐变强调，但不要整页彩色。
- 强调方式要多样：描边绘制、呼吸、局部放大、聚焦框、线条流光、节点脉冲、选项环绕、错误项扫描等。
- 动效服务于讲课注意力，不为炫技而加。
- 题目、选择题、判断题、情景题、误区辨析不能提前暴露答案。答案揭晓必须单独分段，并在对应语音段播放时才显示或强调。

更多细则见 `references/content-authoring-rules.md` 和 `references/visual-design-rules.md`。

题目与答案揭晓规则见 `references/quiz-answer-reveal-rules.md`。

课程内容层的强调动作、模块动效、流程图流光等可以根据内容设计，但要优先复用模板里已经验证过的动效模式；新增动效必须接入统一时间轴。模板动效库见 `references/interaction-motion-library.md`。

## 附录、法规与参考文献

当课程资料中出现附录、法律法规详解、法规原文、政策依据、参考文献、延伸阅读、资料来源等内容时，不要丢弃，也不要全文朗读。将其转为附录展示页：

- 法规类内容展示文件名、来源、关键条款编号和少量摘要。
- 文献类内容展示作者、题名、来源和阅读用途。
- 视觉展示原则上保留全部条目；一页放不下就拆成多个附录页，不得只挑少数代表项。
- 法规、文献、资源中的 URL 或 Markdown 链接必须在页面上显示，不得只保留标题。
- 附录页优先提高信息密度，减少分页数量；原文是表格时优先用表格或紧凑清单。
- 整个附录区只在最开始生成一段总导览语音，后续所有附录资料页通常静默快速展示，约 2 秒/页。
- 附录页也必须接入 `slideSegments`、小火车进度条、统一时间轴和 MP4 导出。

附录细则见 `references/appendix-display-rules.md`。

## 语音与注意力单元

一页幻灯片不要只合成一整段音频。根据页面内容拆成“注意力单元”：

- 不限制每页语音段数；按教学注意力切分，标题、每个场景、每道题、答案揭晓、解释总结都可以独立成段。
- 一页有 3 个关键模块，通常生成 3 段语音；一页有 4 个场景和答案揭晓，就应生成更多段。
- 每段语音对应一个或多个页面元素。
- 播放该段语音时，对应元素执行区别于其他元素的动作。
- 动作不局限于高亮，可以是描边、呼吸、放大、聚焦、流光、节点脉冲等。
- 对题目页，提问段和答案揭晓段必须拆开。答案文字、正确项高亮、错误项扫描、“全错/选B”等结论只能在答案揭晓段触发。
- 对附录页，整个附录区只在开头配总导览语音，后续附录资料页用静默时长或等效机制进入时间轴。

音频资源放入 `audio/segments/`，脚本文本放入 `scripts/segments/`。HTML 中的 `slideSegments` 必须描述每段音频、聚焦元素和强调模式。

默认使用固定 MMX 男声参数合成语音，除非用户明确要求换声音、调整语速音高或使用声音克隆。MMX 语音合成细则和默认命令见 `references/audio-segmentation-rules.md`。

## 背景音乐

默认给课程加入一首轻柔纯音乐作为全程背景音乐，音量明显低于人声。内置音乐库位于 `assets/background-music/mixkit-calm/`，默认建议使用 `01-serene-view-443.mp3`，默认音量 `-24dB`。

生成课程时把选中的音乐复制到课程输出的 `assets/background-music/`，在 HTML 中声明 `backgroundMusicConfig`。导出 MP4 时将背景音乐循环并以低音量混入旁白音轨。

背景音乐规则、音量档位和验收提示见 `references/background-music-rules.md`。

## HTML 播放与导出要求

普通播放：

- 直接打开 HTML 时显示“开始课程”入口。
- 点击后自动播放语音，并按音频段落自动推进。
- 点击后再启动背景音乐低音量循环，避免浏览器自动播放限制。
- 支持上一页、下一页、播放暂停、讲稿面板等模板已有交互。

导出模式：

- URL 使用 `?export=1`。
- 不显示开始遮罩。
- 隐藏上一页、播放、下一页等交互按钮，只保留适合视频观看的小火车进度条和必要页码。
- 暴露 `window.__deckExport`，至少包含 `segments()`、`loadTimeline(durations)`、`seek(time)`、`state()`。
- 背景 iframe 暴露 `window.__backgroundExport.seek(time)`。
- 所有动画由统一时间 `time` 控制。

关键约束见 `references/animation-timeline-rules.md`。

## MP4 导出

默认工作流不是一口气导出视频。课程 HTML、分段讲稿、分段语音都准备好后，在执行耗时 MP4 导出前，先向用户汇报 HTML 地址和中间产物位置，请用户确认是否可以导出。用户确认后再运行 MP4 导出。详见 `references/html-review-before-export.md`。

只使用最终成功方案：

1. 启动本地 HTTP 服务。
2. 用 Playwright 打开 HTML 的 `?export=1` 模式。
3. 等待 `window.__deckExport.mode === true`。
4. 等待背景 iframe 的 `__backgroundExport.seek` 就绪。
5. 读取 `window.__deckExport.segments()` 得到音频段。
6. 用 `ffprobe` 读取每段音频时长。
7. 调用 `window.__deckExport.loadTimeline(durations)` 建立时间轴。
8. 拼接音频。
9. 对每一帧调用 `window.__deckExport.seek(t)`，截图送入 FFmpeg。
10. 输出 H.264 + AAC 的 16:9 MP4。

不要使用系统录屏、OBS、浏览器窗口录制、HyperFrames 录浏览器界面、真实播放后再硬拼音频等废弃方案。

命令示例：

```bash
python3 scripts/render_lesson_video_timeline.py \
  --html 课程文件.html \
  --output 课程文件_时间轴导出版.mp4 \
  --width 1600 \
  --height 900 \
  --fps 30 \
  --crf 18
```

导出细则见 `references/mp4-export-rules.md`。

## 交付物

每次课程制作至少交付：

- 一个命名明确的 HTML 文件，不要叫 `index.html`。
- `assets/` 资源目录。
- `audio/segments/` 分段语音。
- `scripts/segments/` 分段逐字稿。
- `assets/background-music/` 中使用的背景音乐。
- 一个 MP4 导出文件，若用户要求导出。
- 简短说明：HTML 地址、MP4 地址、是否使用默认背景、语音来源、背景音乐名称与音量、验证结果。

## 验证

完成前必须验证：

- HTML 普通模式能显示开始入口。
- HTML 导出模式能暴露 `window.__deckExport`。
- HTML 能暴露当前背景音乐配置，普通播放点击开始后能播放背景音乐。
- 背景 iframe 能暴露 `window.__backgroundExport.seek`。
- 所有 CSS/Web Animations 在导出模式被统一暂停并由 `seek(time)` 控制。
- MP4 是 16:9、30fps、H.264/AAC，音视频时长对齐。
- 抽取首帧、中段、尾帧检查不是黑屏/白屏。

如果有任何验证失败，先修复再交付。
