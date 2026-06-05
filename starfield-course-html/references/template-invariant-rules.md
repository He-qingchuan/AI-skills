# 母版不可变规则

## 原则

课程内容可以变化，课程外壳不能被重新设计。制作新课程时，以 `assets/template/starfield-course-template.html` 作为源码母版，替换课程内容层、分段音频、素材和课程相关动效配置。

不要从空白 HTML 手写一个“看起来相似”的版本。

## 不可变区域

除非用户明确要求，否则以下内容必须 1:1 保留模板源码结构和视觉实现：

- 星空背景 iframe：`.background-frame`
- 背景文件：`assets/background.html`
- 本地 Three.js：`assets/vendor/three.min.js`
- 右上角华大教育 Logo：`.brand-logo`
- 底部控制条结构：`.chrome`
- 小火车进度条：`.progress`、`.progress::before`、`.progress::after`、`.progress span`、`.train-head`、`.train-head::before`、`.train-head::after`
- 进度点生成逻辑：`slides.forEach(... progress.appendChild(bar))`
- 进度更新逻辑：`progress.style.setProperty("--ratio", ratio)`、`done`、`active`
- 导出接口：`window.__deckExport`
- 背景导出接口：`window.__backgroundExport`
- 统一动画时钟：`syncExportClock(time, item)`

如果新课件中的 `.chrome`、`.progress` 或 `.train-head` 源码与模板不一致，且用户没有要求修改进度条或控制条，视为不达标。

自定义背景主题时也适用这些不可变规则。只允许替换 `assets/background.html` 及其直接依赖资源，不要借“换背景”重写主 HTML 的播放器外壳。

使用内置候选主题时也一样：从 `assets/background-themes/<theme-slug>/background.html` 复制为课程输出目录的 `assets/background.html`，不得因此改动 `.brand-logo`、`.progress`、`.train-head`、播放控制、分段语音或导出脚本。

## 可变区域

以下内容属于课程内容层，可以根据课程材料重新设计：

- slide 数量和顺序
- 每页标题、正文、图表、模块和案例
- `slideSegments` 分段语音配置
- 当前语音段对应的 focus 元素
- 与课程内容相关的模块漂浮、强调、流程图、选择题反馈、附录展示布局

可变区域也必须维持整体星空透明风格，并接入统一时间轴。

## 导出模式

普通播放可以保留上一页、播放、下一页等交互按钮。  
MP4 导出模式 `?export=1` 应隐藏交互按钮，只保留视频观看需要的小火车进度条和必要页码。
