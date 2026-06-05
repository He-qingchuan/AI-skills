---
name: html-to-gif
description: |
  🏠 自制技能 — 通过实际项目流程自我总结。
  将 HTML/CSS/Canvas 动画设计稿转换为 GIF 动图。核心管线：HTML 动画设计 → pycairo 逐帧矢量渲染 → Pillow GIF 合成（自动输出高/中/低三版分辨率）。
  触发条件：用户要求将 HTML/CSS 动画导出为 GIF、Canvas 动图转 GIF、生成网页演示用动图、公众号/文档嵌入用 GIF。
  与 ui-ux-pro-max（配色决策）和 frontend-design（布局设计）协作使用。
---

# HTML → GIF 转换引擎

> 🏠 **自制技能** — 本技能由实际项目流程总结提炼，非远程下载。通过 HTML 动画设计 → pycairo 矢量渲染 → Pillow GIF 合成的完整管线，实现从网页设计稿到 GIF 成品的一键转换。

## 触发条件

- 用户要求将 HTML 动画/CSS 动画/Canvas 动画导出为 GIF
- 用户需要为网页演示、公众号文章、Word 文档、PPT 生成动图
- 用户说"把这个做成 GIF"、"导出动画"、"生成动图"、"HTML 转 GIF"

## 核心管线

```
HTML 设计稿（Canvas/CSS 动画源码，保留可修改）
    │
    ├── 配色/风格决策 → ui-ux-pro-max
    ├── 布局/视觉优化 → frontend-design  
    │
    ▼
pycairo 逐帧矢量渲染
    │  用 Python 复现 HTML 中 Canvas 的数学逻辑
    │  （正弦曲线、粒子轨迹、纵深远近）
    │  绘制到 cairo.ImageSurface (FORMAT_ARGB32)
    │
    ▼
Pillow 帧序列合成 GIF
    │  Image.ADAPTIVE 256色调色板
    │  optimize=True, loop=0, disposal=2
    │
    ▼
自动输出 3 版分辨率：
    ├── @3x  大尺寸（按基础×2 等比放大）  高画质 · 演示/印刷
    ├── @2x  中等（基础尺寸）              常规 · 网页/文档嵌入  
    └── @1x  小尺寸（基础÷2 等比缩小）    轻量 · 聊天/快速预览
```

## 渲染引擎：pycairo

使用 pycairo（cairocffi）进行逐帧矢量渲染。**禁止直接使用 Pillow 的 ImageDraw 绘制主体动画**——Pillow 的像素级绘图没有抗锯齿，曲线锯齿严重。

### 关键 API

```python
import cairocffi as cairo

# 创建画布
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
ctx = cairo.Context(surface)

# 颜色（归一化 RGBA 0.0-1.0）
ctx.set_source_rgba(r, g, b, a)

# 平滑曲线
ctx.set_line_width(3.5)
ctx.set_line_cap(cairo.LINE_CAP_ROUND)
ctx.move_to(x, y)
ctx.line_to(x, y)  # 200+ 插值点保证平滑
ctx.stroke()

# 圆形节点
ctx.arc(x, y, radius, 0, 2*math.pi)
ctx.fill()

# 抗锯齿文字
ctx.select_font_face("Font Name", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
ctx.set_font_size(size)
ctx.show_text("text")

# 导出原始像素给 Pillow
buf = surface.get_data()
img = Image.frombuffer("RGBA", (W, H), buf, "raw", "BGRA", 0, 1)
surface.finish()
```

## GIF 合成：Pillow

```python
from PIL import Image

frames = []  # 收集所有帧

# 逐帧渲染后添加
img = Image.frombuffer("RGBA", (W, H), buf, "raw", "BGRA", 0, 1)
frames.append(img.convert("P", palette=Image.ADAPTIVE, colors=256))

# 输出三版分辨率
for scale, label in [(2, '@3x'), (1, '@2x'), (0.5, '@1x')]:
    if scale != 1:
        scaled = [f.resize((int(W*scale), int(H*scale)), Image.LANCZOS) for f in frames]
    else:
        scaled = frames
    scaled[0].save(f'output{label}.gif', save_all=True, append_images=scaled[1:],
                   duration=65, loop=0, optimize=True, disposal=2)
```

## HTML 交互功能

每个动画 HTML 必须包含以下功能，使用 `algorithmic-art` 的 viewer 模板作为骨架：

| 功能 | 实现方式 |
|------|---------|
| **Seed 控制** | 数字输入框 + Prev/Next/Random 按钮，保证每次生成可复现 |
| **参数滑块** | `input[type=range]`，根据动画需求定义（如速度、振幅、粒子数、光晕强度等） |
| **颜色选择器** | `input[type=color]`，至少覆盖前景色和背景色 |
| **Save PNG** | p5.js `saveCanvas()` 或 Canvas `toDataURL()` 导出当前帧 |
| **Save GIF** | `gif.js` 客户端编码（见下方实现），捕获 60 帧，进度显示，自动下载 |
| **Reset** | 一键恢复默认参数 |

### Save GIF 按钮实现

```html
<!-- CDN 必须用 jsdelivr，cdnjs 没有 gif.js -->
<script src="https://cdn.jsdelivr.net/npm/gif.js@0.2.0/dist/gif.js"></script>
```

```javascript
function saveGIF() {
  const canvas = document.querySelector('canvas');
  // workers:0 必须在主线程运行，避免 CDN Worker 跨域被 CORS 拦截
  const gif = new GIF({ workers: 0, quality: 10, width: W, height: H, repeat: 0 });

  gif.on('finished', blob => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'animation.gif';
    a.click();
  });

  gif.on('progress', p => { /* 更新按钮文字为百分比 */ });

  let count = 0;
  function capture() {
    if (count >= 60) { gif.render(); return; }
    gif.addFrame(canvas, { delay: 80, copy: true });
    count++;
    setTimeout(capture, 80);
  }
  capture();
}
```

## 已知陷阱与应对

| 陷阱 | 现象 | 应对 |
|------|------|------|
| **Pillow 画动画** | 曲线锯齿、外观粗糙 | ⛔ 禁止用 Pillow ImageDraw 画主体。始终用 pycairo 渲染 |
| **Playwright 无头截图** | Canvas `data-hidden=true`，截图全黑/全白（0 有效像素）。即使 xvfb 真屏幕模式也不渲染 Canvas 2D 内容——这是 Chromium 环境层问题，无法绕过。**绝对不要尝试 Playwright 截图路线** | ⛔ 必须走 pycairo 渲染。在 SKILL.md 中明确标注此陷阱，不要让未来的执行者浪费时间 |
| **gif.js Worker 跨域** | Save GIF 按钮无反应，浏览器控制台 CORS 错误 | ✅ `workers: 0` 强制走主线程 |
| **gif.js CDN 404** | 脚本加载失败 | ✅ 用 `jsdelivr` 不要用 `cdnjs` |
| **pycairo 字体缺失** | `show_text` 显示方框或报错 | ✅ try/except 降级到默认字体 `cairo.ToyFontFace` |
| **GIF 色表溢出** | 复杂渐变产生超过 256 色，画面出现色块 | ✅ `palette=Image.ADAPTIVE, colors=256` |
| **GIF 帧为空** | 输出文件 < 5KB，全一色 | ✅ 用 Python Counter 统计第一帧颜色分布，非空才交付 |

## 交付验证

每个 GIF 输出后必须验证。注意：部分动画（雷达图、散点图）背景面积大，单色占比高是正常的，不应误判为空白。

```python
from PIL import Image
from collections import Counter

img = Image.open('output.gif')
img.seek(0)
data = list(img.getdata())
counter = Counter(data)

# 检查 1: 颜色多样性（排除纯背景的误判）
distinct_colors = len([k for k, v in counter.items() if v > 10])
if distinct_colors < 20:
    raise ValueError(f"GIF frame too uniform: only {distinct_colors} distinct colors")

# 检查 2: 文件大小合理
if os.path.getsize('output.gif') < 5000:
    raise ValueError("GIF file too small, likely blank")
```

## 协作技能

| 技能 | 调用时机 | 作用 |
|------|---------|------|
| `ui-ux-pro-max` | 设计前 | 跑 `search.py --design-system` 获取配色方案/风格建议 |
| `frontend-design` | 视觉实现 | HTML 布局、间距系统、字体层级、视觉层次 |
| `algorithmic-art` | HTML 骨架 | 提供 viewer 模板（侧栏 + 画布 + Seed/参数/颜色控制区） |

## 工作流程

1. **理解动画需求** — 用户要做什么？DNA 螺旋？雷达图？粒子动画？
2. **委托配色** — 调用 `ui-ux-pro-max` 跑 `--design-system` 拿配色板
3. **编写 HTML 源码** — Canvas/CSS 动画 + 交互面板（Seed/参数/颜色/Save 按钮）
4. **Python 数学复现** — 把 HTML 中的动画逻辑用 Python + pycairo 逐帧实现
5. **合成三分辨率 GIF** — Pillow 合帧 + 等比缩放
6. **验证** — 帧非空（distinct colors > 20）、颜色多样、文件大小 > 5KB
7. **交付** — HTML 源码 + 3 个 GIF 文件

## 已验证测试用例

| 用例 | 描述 | 结果 |
|------|------|------|
| 秋树湖畔 | 秋天小树 + 落叶 + 湖面涟漪 + 天空渐变 | ✅ 3 分辨率通过 |
| 能力雷达图 | 6 轴雷达图从零填充到满 + 百分比标签 | ✅ 3 分辨率通过 |
| 数据关联网络 | 40 个脉冲节点 + 距离连线网络 | ✅ 3 分辨率通过 |

> 以上三用例均通过 html→pycairo→Pillow 管线和双指标验证（distinct colors > 20 + 文件 > 5KB）
