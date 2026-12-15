---
name: bela-tiny-png
description: "对本地文件夹位图做批量压缩、缩放、转 WebP/AVIF/JPEG/PNG 与 16 种社媒平台裁切（默认本地零 Key 免费离线运行，不上传原图、不限张数；可选 --engine tinypng 启用 TinyPNG 云端极限压缩与 AI 主体裁切）。当用户说压缩图片、批量压缩、图片瘦身、转 WebP/AVIF、压 iPhone HEIC 照片、批量改尺寸、生成小红书/公众号/朋友圈/IG/X/抖音多平台图、或使用 tinypng 时触发。不适用于 AI 修图抠图、矢量编辑、RAW 解码或视频/GIF。Use when the user asks to batch compress, resize, convert (WebP/AVIF/JPEG/PNG), or generate social-media presets for a local image folder."
metadata:
  version: "2.0.0"
---

# bela-tiny-png · 图片批量处理（本地离线首选 + 可选 TinyPNG 云端）

对本地文件夹里的位图做「压缩 + 缩放 + 转格式 + 社媒多尺寸 + EXIF 保留」。**默认走本地离线引擎（`--engine local`）**：零 API Key、免费、不上传原图、不限张数；用户需要 TinyPNG 云端压缩或 AI 主体识别裁切时，再加 `--engine tinypng`。

`<SKILL_DIR>` 指当前 `SKILL.md` 所在目录，执行命令时替换为实际绝对路径；路径含空格或中文必须加双引号。

---

## 一、双引擎路由

| 模式 | 参数 | 依赖与隐私 | 适用场景 |
|---|---|---|---|
| **本地离线（默认）** | `--engine local`（可省） | 仅需 Python 3 + `Pillow`（macOS 自动用 `sips` 解 HEIC，其他平台可装 `pillow-heif`）；**原图不离开本机，不限张数** | 绝大多数日常批量压缩、转 WebP、社媒 16 种尺寸、隐私客片/内网素材 |
| **TinyPNG 云端（可选）** | `--engine tinypng` | 需 `tinify` 库 + TinyPNG API Key（免费 500 次/月），会上传图片到 TinyPNG 服务器 | 用户点名 TinyPNG、需要云端 AI 主体智能裁切（`cover`/`thumb`）或无本地 AVIF 插件时转 AVIF |

---

## 二、边界（什么时候不要用）

| 用户想做 | 不在本 Skill 范围 | 建议替代 |
|---|---|---|
| AI 修图（去水印 / 去物体 / 抠图 / 美颜） | 仅做编码压缩与几何裁切 | 用图像编辑工具或宿主生图/改图能力 |
| 矢量图（SVG / AI / PDF）或 RAW（CR2 / NEF / ARW / DNG） | 仅处理位图（PNG/JPG/WebP/HEIC） | 矢量用对应编辑器；RAW 先转 JPG/HEIC |
| GIF 动图或视频压缩 | 仅静图 | 用 FFmpeg |
| 加水印、拼图、单张传图床 | 仅本地批处理 | 分别用脚本或图床 |

---

## 三、标准执行流程（4 步）

### Step 1：前置环境检查

- **本地模式（默认）**：确认 `Pillow` 可用；缺失时引导安装 `pip install --quiet pillow --break-system-packages`。可先跑 `python3 "<SKILL_DIR>/scripts/compress.py" --show-config` 查看本地引擎、HEIC 与可选 Key 状态。
- **云端模式（仅用户指定 `--engine tinypng` 时）**：检查 `tinify` 并运行 `python3 "<SKILL_DIR>/scripts/compress.py" --check-api-key`。若退出码为 `4`（未配置 Key），先提示「不配 Key 也能直接用默认本地离线模式」，若用户坚持用云端再引导到 https://tinypng.com/developers 获取后在本机终端运行 `--set-api-key`（禁止让用户把密钥贴进公开仓库）。

### Step 2：按 5 维拆解需求

1. **源文件夹**：未提供先询问。
2. **输出位置**：默认传 `--output "<源>_compressed"` 保护原图；仅当用户明确要求「原地覆盖」时才省略 `--output` 并搭配 `--backup`。
3. **尺寸变换**：`--resize-method scale|fit|cover|thumb` + `--width`/`--height`，或 `--preset <名>` / `--multi-size <组合包或逗号列表>`（逗号间不可有空格）。
4. **格式与质量**：`--convert webp|avif|jpeg|png|auto`；透明 PNG 转 JPEG 加 `--background white`（或 `"#000000"`）；本地模式可用 `--quality 1-100`（默认 `82`，`>=95` 时 PNG 保持纯无损优化）。
5. **元数据与过滤**：`--preserve creation|location|copyright|all`（默认剥离保护隐私）；`--exclude "*.thumb.*"`；`--no-overwrite`；`--force` 忽略缓存；`--workers 1-16`。

### Step 3：🔴 执行前确认点（CHECKPOINT）

遇到以下任一情况必须先用问号向用户确认，收到明确同意后再执行：

| 触发条件 | 必问内容 |
|---|---|
| 用户要求**原地覆盖**且未加 `--backup` | 「确定直接覆盖原图不留备份吗？建议加 `--backup` 或输出到独立目录。」 |
| 首次使用**云端模式 `--engine tinypng`** | 「云端模式会把待处理图片上传到 TinyPNG 服务器并消耗每月 500 次配额，确认继续还是改用本地离线模式？」 |
| 云端模式估算调用数（`图片数 × 预设数 × 格式数`）**> 100** 或超剩余配额 | 报出估算调用数与已用配额，询问先 `--dry-run`、切本地模式还是直接跑。 |

### Step 4：执行并核对结果

运行 `python3 "<SKILL_DIR>/scripts/compress.py" "<源目录>" [选项]`（可先加 `--dry-run` 预演）。脚本完成后会在终端输出 Markdown 汇总表、节省体积与耗时（仅用户需要落盘报告时加 `--write-report`）。

- **全部成功**：原样展示汇总表，并提示输出目录位置供抽查画质。
- **部分失败**：列出失败文件名和 `error_type`，提示可加 `--no-overwrite` 仅重试失败项。
- **本地缺 AVIF 编码器**：如报错提示未启用 AVIF，引导安装 `pip install pillow-avif-plugin --break-system-packages`，或改 `--convert webp` / `--engine tinypng`。
- **云端配额耗尽（退出码 6）**：说明已处理图片完好保存在输出目录，建议切回默认本地模式（`--engine local --no-overwrite`）零成本接着跑完剩余图片。

---

## 四、高频命令速查表

> `<S>` = `<SKILL_DIR>/scripts/compress.py`，`<F>` = 目标文件夹（加双引号）。

| 场景 | 命令 |
|---|---|
| 本地批量压缩到新目录（默认） | `python3 "<S>" "<F>" --output "<F>_compressed"` |
| 本地压缩 + 调画质 88 | `python3 "<S>" "<F>" --output "<F>_compressed" --quality 88` |
| 原地压缩并自动备份原图 | `python3 "<S>" "<F>" --backup` |
| 批量转 WebP | `python3 "<S>" "<F>" --convert webp` |
| 透明 PNG 转白底 JPEG | `python3 "<S>" "<F>" --convert jpeg --background white` |
| 等比缩到宽 1080px | `python3 "<S>" "<F>" --resize-method scale --width 1080` |
| 生成小红书 3:4 竖图 | `python3 "<S>" "<F>" --preset xiaohongshu` |
| 一键国内全平台 + WebP | `python3 "<S>" "<F>" --multi-size zh-social --convert webp` |
| 保留拍摄时间（去除 GPS） | `python3 "<S>" "<F>" --output "<F>_out" --preserve creation` |
| 改用 TinyPNG 云端极限压缩 | `python3 "<S>" "<F>" --engine tinypng --output "<F>_tinypng"` |
| 预演不落盘 / 查看预设与配置 | 任意命令加 `--dry-run`；或 `--list-presets` / `--show-config` |

### 内置 16 种社媒预设与组合包

- **小红书**：`xiaohongshu` (1080×1440 fit) · `xiaohongshu-square` (1080×1080 fit)
- **微信**：`wechat-cover` (900×383 cover) · `wechat-content` (900 scale) · `moments` (1080×1080 fit)
- **Instagram**：`instagram-square` (1080×1080 fit) · `instagram-portrait` (1080×1350 fit) · `instagram-story` (1080×1920 cover)
- **Twitter / X**：`twitter-post` (1600×900 fit) · `twitter-square` · `twitter-portrait` · `twitter-header` (1500×500 cover) · `twitter-card` (1200×628 cover)
- **微博 / 抖音 / 缩略图**：`weibo` (1242×1660 fit) · `douyin` (1080×1920 cover) · `thumb-300` (300×300 thumb)
- **组合包（`--multi-size`）**：`all-social` · `xhs-pack` · `wechat-pack` · `instagram-pack` · `twitter-pack` · `zh-social` · `global-social`

### 退出码速查

`0` 成功 · `1` 文件夹不存在 · `2` 缺依赖（本地缺 Pillow / 云端缺 tinify）· `3` API Key 无效 · `4` 云端未配 Key · `5` 缺源文件夹 · `6` 云端配额耗尽 · `7` 参数非法或冲突
