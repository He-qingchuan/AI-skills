# MP4 导出规则

## 推荐管线

使用 `scripts/render_lesson_video_timeline.py`。

该脚本做以下事情：

1. 检查 `ffmpeg` 和 `ffprobe`。
2. 启动本地 HTTP 服务。
3. 用 Playwright 打开 HTML 的 `?export=1`。
4. 等待主页面和背景导出接口就绪。
5. 读取所有分段描述，包括真实音频段和静默展示段。
6. 用 `ffprobe` 获取每段真实音频时长；静默展示段使用其 `duration`。
7. 调用 `loadTimeline(durations)` 建立时间轴，真实音频段和静默展示段都必须进入时间轴。
8. 拼接所有音频为一条音轨；静默展示段由脚本生成同等长度的静音音频。
9. 读取 HTML 的 `backgroundMusic()` 配置，或使用命令行指定的背景音乐；将背景音乐循环并按 `gainDb` 降低音量混入旁白音轨。
10. 按 30fps 循环：`seek(t)`、截图、写入 FFmpeg。
11. 输出 H.264/AAC MP4。

导出模式下不要把普通播放的交互按钮录入视频。HTML 应在 `?export=1` 时隐藏上一页、播放、下一页等按钮，只保留小火车进度条和必要页码。

## 命名

HTML 不要命名为 `index.html`。  
MP4 使用与课程名相关的清晰名称，例如：

`第1课时_伦理基础与历史案例_星空课程版_时间轴导出.mp4`

## 质量参数

默认：

- `--width 1600`
- `--height 900`
- `--fps 30`
- `--crf 18`
- JPEG 截图质量 `92`
- 音频 AAC `160k`
- 背景音乐默认 `gainDb = -24`，可用 `--background-gain-db` 调整。

背景音乐参数：

```bash
python3 scripts/render_lesson_video_timeline.py \
  --html 课程文件.html \
  --output 课程文件_时间轴导出版.mp4 \
  --background-music assets/background-music/01-serene-view-443.mp3 \
  --background-gain-db -24
```

如果用户不想要背景音乐：

```bash
python3 scripts/render_lesson_video_timeline.py --html 课程文件.html --no-background-music
```

## 不采用的方案

- 不使用 OBS 或系统录屏。
- 不录浏览器边框、翻译按钮、地址栏。
- 不使用会把浏览器整体录进去的窗口录制。
- 不使用真实播放视频再外部硬拼音频的方式。
- 不使用没有统一时间轴的导出。

## 验证命令

导出后用 `ffprobe` 检查：

```bash
ffprobe -v error \
  -show_entries format=duration,size \
  -show_entries stream=index,codec_type,codec_name,width,height,avg_frame_rate,duration \
  -of default=noprint_wrappers=1 \
  输出文件.mp4
```

抽帧检查：

```bash
ffmpeg -y -ss 1 -i 输出文件.mp4 -frames:v 1 verify_start.jpg
ffmpeg -y -ss 180 -i 输出文件.mp4 -frames:v 1 verify_mid.jpg
ffmpeg -y -ss 360 -i 输出文件.mp4 -frames:v 1 verify_tail.jpg
```

音量检查：

```bash
ffmpeg -i 输出文件.mp4 -af volumedetect -f null -
```
