# 星空课程母版清单

这些文件组成默认星空课程母版。制作新课程时优先复制整个 `assets/template/` 到新课程目录，再替换课程内容、音频、图片和页面结构。

## 固定文件

- `starfield-course-template.html`  
  最终成功版 HTML 母版，包含普通播放模式、导出模式、分段音频逻辑、小火车进度条和统一动画时间轴。

- `assets/background.html`  
  星空动态背景。普通播放时使用浏览器动画时间；导出模式通过 `window.__backgroundExport.seek(time)` 接入统一时间轴。

- `assets/vendor/three.min.js`  
  背景使用的 Three.js 本地依赖。保持本地化，避免离线不可用。

- `assets/华大logo1.png`  
  默认右上角 Logo。除非用户明确要求替换，否则保留。

- `assets/background-music/01-serene-view-443.mp3`  
  默认低音量背景音乐。普通播放时点击“开始课程”后播放；导出 MP4 时按 `gainDb = -24` 循环混入旁白音轨。

## 可替换内容

- 幻灯片正文 DOM。
- `slideSegments` 音频段配置。
- `audio/segments/` 分段语音。
- `scripts/segments/` 分段讲稿。
- 课程图片素材。

## 不要随意改

- `.background-frame` iframe 结构。
- `.brand-logo` 默认位置和基本动效。
- `.chrome` 底部控制条结构。
- `.progress` 与 `.train-head` 小火车进度条。
- `window.__deckExport` 接口。
- `syncExportClock(time, item)` 的统一时间轴思想。
- `window.__backgroundExport` 接口。
- `backgroundMusicConfig` 默认音乐结构和 `window.__deckExport.backgroundMusic()`。

## 自定义背景

如果用户不使用默认星空背景，只替换 `assets/background.html` 及其直接依赖资源。新的背景仍必须实现 `window.__backgroundExport.seek(time)`，并在导出模式下按绝对时间 `time` 渲染。不要替换主 HTML、Logo、小火车、背景音乐或 MP4 导出脚本。
