# 背景音乐规则

## 音乐库

内置背景音乐目录：

`assets/background-music/mixkit-calm/`

当前内置 20 首 Mixkit calm 分类音乐，清单见：

- `assets/background-music/mixkit-calm/README.md`
- `assets/background-music/mixkit-calm/manifest.json`

来源与许可：

- Source: https://mixkit.co/free-stock-music/mood/calm/
- License: https://mixkit.co/license/#musicFree
- 只使用页面结构化数据中标注 `Mixkit Stock Music Free License` 的曲目。

后续如果扩展音乐库，只能加入明确免版权、可免费用于项目、CC0 或明确授权可商用的音乐。不要下载版权不明的商业音乐。

## 默认使用

课程默认使用一首轻柔、轻灵、不抢人声的纯音乐作为全程背景音乐。推荐默认：

`assets/background-music/mixkit-calm/01-serene-view-443.mp3`

生成具体课程时，应把选中的曲目复制到课程输出目录，例如：

`assets/background-music/01-serene-view-443.mp3`

HTML 中声明：

```js
const backgroundMusicConfig = {
  src: "assets/background-music/01-serene-view-443.mp3",
  title: "Serene View",
  artist: "Arulo",
  gainDb: -24,
  volume: 0.063
};
```

普通播放时，用户点击“开始课程”后再启动背景音乐，避免浏览器自动播放限制。

## 音量

背景音乐必须明显低于讲课人声，默认不要抢旁白。

推荐档位：

- `quiet`: `gainDb = -30`，非常轻，只提供空间感。
- `soft`: `gainDb = -27`，轻柔背景。
- `default`: `gainDb = -24`，默认课堂背景。
- `present`: `gainDb = -21`，音乐存在感略强。
- `strong`: `gainDb = -18`，仅当用户明确要求更明显时使用。

默认使用 `-24dB`。如果人声较轻、音乐仍然明显，降到 `-27dB` 或 `-30dB`。

参考依据：多篇视频/旁白混音建议把背景音乐放在旁白下方约 `-18dB` 到 `-24dB`，更保守的播客/课程类场景可放到 `-20dB` 到 `-30dB`。本技能默认取 `-24dB`，优先保证讲课清晰。

HTML `volume` 可用 `10 ** (gainDb / 20)` 近似换算：

- `-30dB` -> `0.032`
- `-27dB` -> `0.045`
- `-24dB` -> `0.063`
- `-21dB` -> `0.089`
- `-18dB` -> `0.126`

## 附录段落

附录区只在开头讲一段总导览。导览结束后，后续附录页快速静默展示，背景音乐继续播放。这样观众不会觉得突然无声，也不会被反复导览拖慢节奏。

## MP4 导出

导出脚本应将旁白合成音轨与背景音乐混音：

- 背景音乐循环铺满全片。
- 背景音乐按 `gainDb` 降低音量。
- 输出仍为 AAC 音轨。
- 默认不做复杂自动 ducking，先使用保守低音量；如果用户觉得抢人声，再降低档位。

## 验收提示

HTML 做完、MP4 导出前必须告诉用户：

- 当前背景音乐名称。
- 当前音量档位和 `gainDb`。
- 音乐库试听目录。
- 用户可以要求换曲、调大或调小音量。

不要在用户未确认前导出耗时 MP4。
