<p align="center">
  <strong>简体中文</strong> · <a href="./README.en.md">English</a>
</p>

<h1 align="center">bela-skills · 李贝拉的 Agent Skills</h1>

<p align="center">
  <strong>李贝拉 Bela（AI 自媒体 / 产品经理）的 10 个精选 Agent Skill——覆盖口播剪辑、B-roll 配画、章节进度条、手绘图解、视频帧艺术化、视频号拆解、App 图标提取、手写转字体与图片批处理。</strong>
</p>

<p align="center">
  <a href="https://skills.sh/belalee-ai/bela-skills"><img src="https://skills.sh/b/belalee-ai/bela-skills" alt="skills.sh"></a>
</p>

<p align="center">
  <a href="#30-秒上手"><strong>30 秒上手</strong></a>
  &nbsp;·&nbsp;
  <a href="#按需求找-skill">按需求找 Skill</a>
  &nbsp;·&nbsp;
  <a href="#案例预览">案例预览</a>
  &nbsp;·&nbsp;
  <a href="#安装指南">安装指南</a>
  &nbsp;·&nbsp;
  <a href="#使用前要准备什么">环境与边界</a>
  &nbsp;·&nbsp;
  <a href="#更新记录">更新记录</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/belalee-ai">个人主页</a>
</p>

---

## 30 秒上手

### 方式一：一句话让 AI 帮你挑并安装（推荐）
把下面这段话直接发给支持 Skill 的 AI 助手（Claude Code、Codex、Cursor、Antigravity、Gemini CLI 等）：

```text
请先读 https://github.com/belalee-ai/bela-skills 的 README 和 skills.json，
根据我的具体需求推荐 1–3 个最合适的 Skill，说明需要准备的外部工具，
再帮我把选定的 Skill 安装到当前项目。
```

### 方式二：终端一行命令安装
以安装「手绘漫画」为例，在目标项目目录运行：

```bash
npx skills add belalee-ai/bela-skills --skill bela-hand-comic
```

装好后，把你的流程和这句话发给能绘图的 Agent：

> 用 `bela-hand-comic` 把下面的流程画成一张白底手绘图。标出每个判断条件，返工时用箭头指回要重做的步骤。

想先逛再勾选安装，直接运行 `npx skills add belalee-ai/bela-skills`（空格勾选、回车确认，再选目标 Agent 和安装范围）。

---

## 按需求找 Skill

### 分类总览

| 分类 | 数量 | 适用任务 |
| --- | ---: | --- |
| [视频制作](#视频制作) | 2 | 剪口播、接手已有工程、配 B-roll |
| [动效与视觉](#动效与视觉) | 6 | 做章节进度条、手绘图解、视频帧艺术图、App 图标与手写字体 |
| [拆解与归档](#拆解与归档) | 1 | 下载视频号作品，整理带时间码口播稿和配图拆解报告 |
| [日常实用工具](#日常实用工具) | 1 | 批量压缩图片、调整尺寸和转换格式 |
| 选题与口播 / 阅读与沟通 / 开发与发布 / 信息简报 | 0 | 2026-12-12 合集精简后暂空，历史版本见 [docs/MIGRATION.md](docs/MIGRATION.md#历史版本) |

### 视频制作

| 你想做的事 | Skill | 你会拿到 |
| --- | --- | --- |
| 剪一条小红书或视频号口播，或接着剪已有工程 | [个人剪辑 2.0 · `bela-video-editing`](skills/bela-video-editing/SKILL.md) | 按需要交付成片、动效片段或可编辑时间轴 |
| 给口播或分镜补画面 | [B-roll 配画 · `bela-broll`](skills/bela-broll/SKILL.md) | 标出补画时间点，选定风格后分阶段制作素材 |

### 动效与视觉

| 你想做的事 | Skill | 你会拿到 |
| --- | --- | --- |
| 给口播或录屏加章节导航 | [章节进度条 · `bela-jindutiao`](skills/bela-jindutiao/SKILL.md) | 按真实语音对齐的进度条，可选固定或跟随人物 |
| 让作者的贝拉小人物出镜 | [贝拉小人物 IP · `bela-ip-pic`](skills/bela-ip-pic/SKILL.md) | 与随包角色参考保持一致的手绘插画（作者 IP 专用） |
| 画一段故事，或讲清概念和流程 | [手绘漫画 · `bela-hand-comic`](skills/bela-hand-comic/SKILL.md) | 手绘连环画、简约知识卡、流程图或对比图 |
| 用视频里的一帧做艺术图 | [视频帧艺术化 · `bela-videoframe-art`](skills/bela-videoframe-art/SKILL.md) | 原尺寸参考帧和按确认风格生成的艺术图 |
| 提取 App 官方高清图标 | [App 图标提取 · `bela-app-icon-picker`](skills/bela-app-icon-picker/SKILL.md) | 从本机应用或 App Store 获取的 1024px 透明圆角 PNG |
| 把手写字照片做成字体 | [手写字转字体 · `bela-draw-your-font`](skills/bela-draw-your-font/SKILL.md) | 可安装的 TTF，也可导出 WOFF、WOFF2 与 CSS |

### 拆解与归档

| 你想做的事 | Skill | 你会拿到 |
| --- | --- | --- |
| 下载并分析视频号作品 | [视频号下载与拆解 · `bela-wechat-channel-video-download-and-analysis`](skills/bela-wechat-channel-video-download-and-analysis/SKILL.md) | MP4、校对后的口播稿和带时间轴的配图报告（存本地或飞书） |

### 日常实用工具

| 你想做的事 | Skill | 你会拿到 |
| --- | --- | --- |
| 批量压缩并转换文件夹图片 | [图片压缩 · `bela-tiny-png`](skills/bela-tiny-png/SKILL.md) | 按指定社媒尺寸和格式压缩后的图片 |

---

## 案例预览

<table>
<tr>
<td width="50%"><a href="skills/bela-hand-comic/references/diagram-demos.md"><img src="docs/previews/bela-hand-comic-flowchart.webp" alt="白底墨线流程图，展示角色设计步骤"></a><br><b>手绘漫画 · 流程图</b><br>用分支和箭头讲清步骤、判断和返工。</td>
<td width="50%"><a href="skills/bela-hand-comic/references/diagram-demos.md"><img src="docs/previews/bela-hand-comic-knowledge-card.webp" alt="简约知识卡，讲解 Jev 在应用中的位置"></a><br><b>手绘漫画 · 简约知识卡</b><br>用一张图说明模块关系。更多示例见<a href="skills/bela-hand-comic/references/diagram-demos.md">手绘图库</a>。</td>
</tr>
<tr>
<td width="50%"><a href="skills/bela-jindutiao/SKILL.md"><img src="docs/previews/bela-jindutiao-preview.png" alt="章节进度条静态预览，三章从左向右填充"></a><br><b>章节进度条 · 静态预览</b><br>演示三章进度填充，实际制作时按真实口播词轴校时。</td>
<td width="50%"><a href="skills/bela-broll/references/style-routing.md"><img src="skills/bela-broll/assets/styles/s02-apple-minimal-triptych.png" alt="B-roll 的 S02 简约贴纸风格参考图"></a><br><b>B-roll · 简约贴纸风格参考</b><br>可对照<a href="skills/bela-broll/references/style-routing.md">五种风格参考</a>按镜头自由选画法。</td>
</tr>
</table>

---

## 安装指南

先准备 Node.js 和 npm。当前核对的 `skills` CLI 1.8.1 要求 **Node.js ≥ 22.20.0**，最新要求以 [skills CLI 文档](https://github.com/vercel-labs/skills) 为准。

```bash
# 仅列出全部可安装的 Skill
npx skills add belalee-ai/bela-skills --list

# 单独安装并指定 Agent（如 codex / claude-code / cursor / gemini-cli）
npx skills add belalee-ai/bela-skills --skill bela-video-editing -a codex

# 一次安装多个配套 Skill
npx skills add belalee-ai/bela-skills --skill bela-video-editing --skill bela-broll
```

<details>
<summary><strong>全局安装、全选安装与无 npx 手动复制</strong></summary>

全局安装到 Claude Code：

```bash
npx skills add belalee-ai/bela-skills --skill bela-hand-comic -a claude-code -g
```

全选全部 10 个 Skill 再选择目标：

```bash
npx skills add belalee-ai/bela-skills --skill '*'
```

`-y` 可跳过交互确认；`--all` 会全选 Skill 与 Agent 并跳过确认。完整参数见 [skills CLI 命令说明](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)。

如果当前环境无法运行 `npx`，可浅克隆后复制完整的 `skills/<name>/` 目录（务必保留其中的脚本、模板与参考图）：

```bash
git clone --depth 1 https://github.com/belalee-ai/bela-skills.git /tmp/bela-skills
mkdir -p .claude/skills
cp -r /tmp/bela-skills/skills/bela-hand-comic .claude/skills/
```

</details>

---

## 使用前要准备什么

安装 Skill 只提供流程说明、脚本与随包参考图；外部软件、账号、API 密钥和模型额度需按实际任务另备：

| Skill | 使用前确认 |
| --- | --- |
| `bela-video-editing` | 作者的个人剪辑流程；按交付方式准备 FFmpeg、动效工具或 MCP 时间轴，需要进度条时另装 `bela-jindutiao`。 |
| `bela-broll` | 准备口播或分镜；按静帧、拼贴或动画选择 [制作工具](skills/bela-broll/references/backend-routing.md)。 |
| `bela-jindutiao` | 准备唯一口播音频、词级时间与工程参数；支持 `HyperFrames`/`Remotion` 透明叠层视频直出，或 `ChatCut`/`Editroom` 可编辑工程。 |
| `bela-hand-comic`、`bela-ip-pic` | 自动路由当前宿主内置或已配置的参考图生图/编辑工具，交付前强制看图自检；前者支持自定义角色，后者专用于作者 Bela IP。 |
| `bela-videoframe-art` | Python ≥ 3.9、Pillow、FFmpeg / ffprobe；支持宿主原生视频预审辅助选帧与通用参考图编辑路由。 |
| `bela-app-icon-picker` | Python 3 和 Pillow；从 App Store 拉取图标时需联网。 |
| `bela-draw-your-font` | Node.js ≥ 18；首次运行需联网下载 CLI，字体在本地生成。改编自 [draw-your-font](https://github.com/danilo-znamerovszkij/draw-your-font)（[MIT](skills/bela-draw-your-font/LICENSE)）。 |
| `bela-wechat-channel-video-download-and-analysis` | 红狐（需 `REDFOX_API_KEY`）与乔木（本机微信）二选一；分析优先走**原生多模态音画直出**（仅需 FFmpeg），离线兜底保留 Whisper + Hypit；归档飞书需飞书 CLI。[配置指南](skills/bela-wechat-channel-video-download-and-analysis/references/setup-and-updates.md) |
| `bela-tiny-png` | **默认本地零 Key 离线运行**（仅需 Python 3 + Pillow，不上传原图、不限张数）；需要云端极限压缩或 AI 主体裁切时可加 `--engine tinypng` 并配置 TinyPNG API Key。 |

> 视频号下载与拆解的偏好保存在 `~/.bela-skills-config/bela-wechat-channel-video-download-and-analysis.config`，可用自然语言随时临时覆盖或重置。

---

## 给 AI Agent 的安装协议

1. 先读取 [`skills.json`](skills.json) 中的 `name`、`title`、`summary`、`category` 和 `path`；用户需求不明确时按任务推荐 1–3 个候选并说明差异。
2. 进入目标项目目录运行 `npx skills add belalee-ai/bela-skills --skill <name>`（非交互环境明确指定 `--skill` 和目标 Agent；仅在用户要求全局安装时加 `-g`）。
3. 无法使用 `npx` 时，完整复制 `skills/<name>/` 目录及随包资源。
4. 安装后核对 `SKILL.md` 与依赖文件，如实说明仍需配置或实测的能力，并提醒用户新开会话加载。

<details>
<summary><strong>目录结构与维护规范</strong></summary>

- 对外分发的 Skill 统一放在 `skills/<name>/`，严格遵循 Agent Skills 规范（仅含 `SKILL.md` 及按需的 `scripts/`、`references/`、`assets/`；不外显多余文档、测试或维护工具），目录名与 YAML `name` 一致。
- 仓库展示预览与迁移记录存放在 `docs/`，开发单测存放在 `tests/`，根目录统一提供 [LICENSE](LICENSE)。新增、改名或下架时，同步更新 `README.md`、`README.en.md`、[`skills.json`](skills.json)、[`skills.sh.json`](skills.sh.json) 与 [迁移清单](docs/MIGRATION.md)。详见 [维护规范](AGENTS.md)。

</details>

---

## 更新记录

- **2026-12-14（Skill 格式规范化与仓库瘦身）**：按 Agent Skills 标准重构根目录与 10 个 Skill 目录——移除不应外显的本地维护工具（`.agents/`、`.claude/`、`skills-lock.json`）、过时内部备忘（`MEMORY.md`、`CLAUDE.md`）、非标准 `agents/openai.yaml` 与随包展示/测试文件，将迁移清单与预览图归入 `docs/`、单测归入 `tests/`，统一根 `LICENSE`、YAML `metadata.version` 与英文素材文件名，并无损/高质量压缩 `assets/` 超大 PNG 原图。
- **2026-12-14（Skill 能力升级）**：结合最新多模态与本地工具能力升级 7 个 Skill —— `bela-tiny-png` 新增默认零 Key 本地离线引擎；`bela-wechat-channel-video-download-and-analysis` 新增原生多模态音画直出路线；`bela-hand-comic` / `bela-ip-pic` / `bela-videoframe-art` 升级通用多模态路由与看图自检闭环；`bela-jindutiao` / `bela-broll` 对齐 `HyperFrames` / 透明叠层双轨架构。
- **2026-12-14（双语文档）**：完善中英文双语 README（新增 [README.en.md](./README.en.md)），整理分类总览与 AI 一句话安装指引，修复 `MIGRATION.md` 与 `skills.json` 中的旧仓库链接。
- **2026-12-12**：精简为 10 个核心高频 Skill，移除已退役工作流依赖，上线按任务找 Skill 导航与案例预览（详见 [docs/MIGRATION.md](docs/MIGRATION.md)）。
- **2026-12-10**：精简 `bela-video-editing` 参考资料并加入交付前看图自审门禁（Self-QA）。
- **2026-11-15**：将全部 Skill 统一迁入 `skills/<name>/` 一层目录结构并接入 `skills.sh` 分发。

---

[skills.sh 合集页](https://skills.sh/belalee-ai/bela-skills) · [机器目录 `skills.json`](skills.json) · [迁移清单](docs/MIGRATION.md) · [维护规范](AGENTS.md) · [MIT 许可](LICENSE)
