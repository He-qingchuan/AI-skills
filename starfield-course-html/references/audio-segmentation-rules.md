# 语音分段与 MMX 规则

## 分段

以注意力单元为单位合成语音：

- 一页标题引入通常 1 段。
- 三个概念模块通常 3 段。
- 不设置最大段数。段数由教学注意力决定，只要每段能对应明确的页面强调动作，就可以继续拆分。
- 如果一页包含标题、四个场景和答案揭晓，通常至少拆成 6 段：标题引入、四个场景、答案揭晓。
- 如果一页包含两个题目，每题有题干、思考、揭晓、解释，则按每个题目的真实讲解节奏拆分，不要为了减少音频文件牺牲强调动作。
- 选择题、判断题、情景题必须至少拆为“题干/思考”和“答案揭晓”两段；正确答案不能和题干合成在同一段。
- 选择题可进一步按题干、选项观察、错误项分析、正确答案、总结拆分。
- 情景案例可按背景、冲突、判断、结论拆分。
- 附录区只在开头合成一段总导览语音；后续所有附录资料页通常不合成语音，用静默时长进入时间轴。

每段语音都要在 HTML 的 `slideSegments` 中登记：

```js
[
  { audio: "audio/segments/slide-02-01.mp3", focus: ["s2-title"], mode: "keyword-glow" },
  { audio: "audio/segments/slide-02-02.mp3", focus: ["s2-lab"], mode: "module-float" }
]
```

题目页可以增加 `reveal` 字段或等效机制，确保答案段开始时才出现答案：

```js
[
  { audio: "audio/segments/slide-03-01.mp3", focus: ["q-a", "q-b", "q-c", "q-d"], mode: "module-float" },
  { audio: "audio/segments/slide-03-02.mp3", focus: ["q-answer"], reveal: ["q-answer"], mode: "answer-ring" }
]
```

静默附录分页可以使用 `duration` 或静音音频，具体实现以导出脚本能读取时间轴为准：

```js
[
  { audio: "audio/segments/appendix-intro.mp3", focus: ["appendix-overview"], mode: "node-flow" },
  { duration: 2, focus: ["appendix-a-page-1"], mode: "module-float" },
  { duration: 2, focus: ["appendix-a-page-2"], mode: "module-float" }
]
```

## 强调模式

可用模式包括但不限于：

- `keyword-glow`：关键词呼吸和文字光晕。
- `module-float`：模块轻微放大、漂浮、边缘呼吸。
- `summary-sync`：总结元素聚焦，其余元素退后。
- `wrong-scan`：错误项轻微红色扫描或降噪。
- `answer-ring`：正确项被细线环绕绘制。
- `node-flow`：节点和连接线出现流光。

强调动作要足够让观众知道当前讲到哪里，但不能盖过正文阅读。

题目页的答案揭晓细则见 `quiz-answer-reveal-rules.md`。附录页的快速展示细则见 `appendix-display-rules.md`。

## 默认 MMX 语音

如果用户没有提供音频，使用 MMX 合成分段语音。默认使用这套已验证的课堂男声参数，除非用户明确说要改变声音、调整语速音高、换模型或使用声音克隆。

默认命令模板：

```bash
mmx speech synthesize \
  --text-file scripts/segments/slide-XX-YY.txt \
  --out audio/segments/slide-XX-YY.mp3 \
  --voice "Chinese (Mandarin)_Gentleman" \
  --model speech-2.8-hd \
  --speed 0.92 \
  --volume 1.0 \
  --pitch -1 \
  --language zh \
  --format mp3 \
  --sample-rate 32000 \
  --bitrate 128000 \
  --output json \
  --quiet
```

默认声音参数含义：

- `--voice "Chinese (Mandarin)_Gentleman"`：温润男声，标准普通话，偏自然、课堂感，不是播音腔。
- `--model speech-2.8-hd`：高清语音模型。
- `--speed 0.92`：比正常略慢，适合讲课。
- `--pitch -1`：音高略低，更沉稳。
- `--volume 1.0`：默认音量。
- `--language zh`：中文语言增强。
- `--format mp3`：输出 MP3。
- `--sample-rate 32000`：采样率 32 kHz。
- `--bitrate 128000`：码率 128 kbps。
- `--output json --quiet`：便于脚本化调用，减少无关输出。

后续课程默认只替换 `--text-file` 和 `--out`。其他控制声音本身的参数保持不变，除非用户明确提出新的声音要求。

合成后保存：

- 文本：`scripts/segments/slide-XX-YY.txt`
- 音频：`audio/segments/slide-XX-YY.mp3`

如果 MMX 未配置或不可用，先说明缺口，不要伪造音频文件。

## 同步

HTML 普通播放时，音频段播放结束后自动进入下一段或下一页。  
MP4 导出时，不依赖真实播放，而是通过每段音频时长建立时间轴。
