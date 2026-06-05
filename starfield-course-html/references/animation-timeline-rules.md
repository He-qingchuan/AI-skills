# 全局时间轴规则

## 原则

导出 MP4 时，所有视觉变化必须由统一时间 `time` 控制。不要让某些元素继续使用真实浏览器时间，否则视频导出时会出现背景正常、Logo 或模块变快的问题。

## HTML 主页面

主页面必须提供：

```js
window.__deckExport = {
  mode: true,
  segments: () => [...],
  loadTimeline: (durations) => ({ totalDuration, segmentCount }),
  seek: (time) => ({ time, totalDuration, slideIndex, segmentIndex }),
  state: () => ({ index, segmentIndex, totalDuration, ratio })
}
```

`seek(time)` 必须完成：

1. 根据时间定位当前 slide 和 segment。
2. 更新页面 DOM 状态。
3. 更新小火车进度条比例。
4. 暂停真实音频播放。
5. 调用背景 iframe 的 `__backgroundExport.seek(time)`。
6. 调用统一动画同步函数，暂停并设置所有 CSS/Web Animations 的 `currentTime`。

## CSS/Web Animations

导出模式下：

- 禁用 transition 时间，避免截图时产生不可控补间。
- 使用 `document.getAnimations({ subtree: true })` 获取动画。
- 对所有动画执行 `pause()`。
- 根据动画类型设置 `currentTime`：
  - 全局动画使用 `globalMs = time * 1000`。
  - 当前页入场动画使用 `slideLocalMs`。
  - 当前语音段强调动画使用 `segmentLocalMs`。

不要只控制某一个元素，例如只修 Logo。所有页面动画都要纳入统一时钟。

## 背景 iframe

背景文件必须提供：

```js
window.__backgroundExport = {
  seek: (time) => ({ time, exportMode: true }),
  state: () => ({ exportMode, time })
}
```

背景中的 Three.js、粒子、轨道、漂浮元素不能在导出模式下依赖累计帧差；应根据传入的绝对时间 `time` 计算状态。

## 新元素接入

新增动效时，先判断它属于哪类时间：

- 全局装饰：用 `globalMs`。
- 当前页入场：用 `slideLocalMs`。
- 当前讲解重点：用 `segmentLocalMs`。

新增 GIF、视频、第三方 iframe、Worker 动画时，必须额外设计 seek 接口；不能假设它们会自动受主页面时间轴控制。
