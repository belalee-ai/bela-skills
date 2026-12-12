# bela-skills · 李贝拉的 Agent Skills

李贝拉 Bela（AI 自媒体 / 产品经理）的 **10 个 Agent Skill**。从一段录好的口播开始，你可以剪成短片、补画面、加章节进度条。做图文时，也可以单独提取 App 图标、画手绘图解或制作手写字体。

[![skills.sh](https://skills.sh/b/belalee-ai/bela-skills)](https://skills.sh/belalee-ai/bela-skills)

[个人站点](https://belalee-website.vercel.app/) · [skills.sh 合集页](https://skills.sh/belalee-ai/bela-skills) · [机器目录 `skills.json`](skills.json)

[30秒上手](#30秒上手) · [按需求找 Skill](#按需求找-skill) · [案例](#案例) · [安装指南](#安装指南) · [使用前要准备什么](#使用前要准备什么) · [给 AI Agent 的协议](#给-ai-agent-的协议) · [目录与维护](#目录与维护)

## 30秒上手

在目标项目目录运行下面的命令，安装手绘漫画 Skill。

```bash
npx skills add belalee-ai/bela-skills --skill bela-hand-comic
```

然后把你的流程和这句话发给能绘图的 Agent。

> 用 bela-hand-comic 把下面的流程画成一张白底手绘图。标出每个判断条件，返工时用箭头指回要重做的步骤。

想先选再装，可以直接运行 `npx skills add belalee-ai/bela-skills`，用空格勾选、回车确认，再选择 Agent 和安装范围。也可以让 Agent 帮你挑。

> 读 https://github.com/belalee-ai/bela-skills 的 README 和 skills.json，按我的需求推荐 1–3 个 Skill，说明要准备的工具，把我选的装到当前项目。

## 按需求找 Skill

### 分类目录

| 分类 | 数量 | 适用任务 |
| --- | ---: | --- |
| [视频制作](#视频制作) | 2 | 剪口播、接手已有工程、配 B-roll |
| [动效与视觉](#动效与视觉) | 6 | 做章节进度条、手绘图、视频帧艺术图、图标和字体 |
| [拆解与归档](#拆解与归档) | 1 | 下载视频号作品，整理口播稿和配图报告 |
| [日常实用工具](#日常实用工具) | 1 | 批量压缩图片、调整尺寸和转换格式 |
| 选题与口播 | 0 | 暂无 |
| 阅读与沟通 | 0 | 暂无 |
| 开发与发布 | 0 | 暂无 |
| 信息简报 | 0 | 暂无 |

### 视频制作

| 你想做的事 | Skill | 你会拿到 |
| --- | --- | --- |
| 剪一条小红书或视频号口播，或接着剪已有工程 | [个人剪辑 2.0 · `bela-video-editing`](skills/bela-video-editing/SKILL.md) | 按需要交付成片、动效片段或可编辑时间轴 |
| 给口播补画面 | [B-roll 配画 · `bela-broll`](skills/bela-broll/SKILL.md) | 标出需要补画面的时间点，选定风格后分阶段制作素材 |

### 动效与视觉

| 你想做的事 | Skill | 你会拿到 |
| --- | --- | --- |
| 给口播或录屏加章节导航 | [章节进度条 · `bela-jindutiao`](skills/bela-jindutiao/SKILL.md) | 按真实语音对齐的进度条，可选固定或跟随进度的人物 |
| 让作者的贝拉小人物出镜 | [贝拉小人物 IP · `bela-ip-pic`](skills/bela-ip-pic/SKILL.md) | 与随包角色参考保持一致的手绘插画 |
| 画一段故事，或讲清一个概念和流程 | [手绘漫画 · `bela-hand-comic`](skills/bela-hand-comic/SKILL.md) | 手绘连环画、知识卡、流程图或对比图 |
| 用一帧视频做艺术图 | [视频帧艺术化 · `bela-videoframe-art`](skills/bela-videoframe-art/SKILL.md) | 选定的原始参考帧和按确认风格生成的艺术图 |
| 获取一个或多个 App 的官方图标 | [App 图标提取 · `bela-app-icon-picker`](skills/bela-app-icon-picker/SKILL.md) | 从本机应用或 App Store 提取的 1024px 透明背景圆角 PNG |
| 把手写字照片做成字体 | [手写字转字体 · `bela-draw-your-font`](skills/bela-draw-your-font/SKILL.md) | 可安装的 TTF，也可导出 WOFF、WOFF2 和 CSS |

### 拆解与归档

| 你想做的事 | Skill | 你会拿到 |
| --- | --- | --- |
| 下载并分析视频号作品 | [视频号下载与拆解 · `bela-wechat-channel-video-download-and-analysis`](skills/bela-wechat-channel-video-download-and-analysis/SKILL.md) | MP4、校对后的口播稿和带时间轴的配图报告，可存本地或飞书 |

### 日常实用工具

| 你想做的事 | Skill | 你会拿到 |
| --- | --- | --- |
| 批量处理一个文件夹的图片 | [图片压缩 · `bela-tiny-png`](skills/bela-tiny-png/SKILL.md) | 按指定尺寸和格式压缩的图片 |

## 案例

<table>
<tr>
<td width="50%"><a href="skills/bela-hand-comic/docs/diagram-demos.md"><img src="skills/bela-hand-comic/docs/images/demo-flowchart.webp" alt="白底墨线流程图，展示角色设计步骤"></a><br><b>手绘漫画 · 流程图</b><br>用分支和箭头讲清步骤、判断和返工。</td>
<td width="50%"><a href="skills/bela-hand-comic/docs/diagram-demos.md"><img src="skills/bela-hand-comic/docs/images/demo-simple-knowledge-card.webp" alt="简约知识卡，讲解 Jev 在应用中的位置"></a><br><b>手绘漫画 · 简约知识卡</b><br>用一张图说明 Jev 与应用的关系。更多示例见<a href="skills/bela-hand-comic/docs/diagram-demos.md">手绘图库</a>。</td>
</tr>
<tr>
<td width="50%"><a href="skills/bela-jindutiao/SKILL.md"><img src="skills/bela-jindutiao/assets/preview.png" alt="章节进度条静态预览，三章从左向右填充"></a><br><b>章节进度条 · 静态预览</b><br>用模拟时间演示填充效果。实际制作时按录好的口播校时。</td>
<td width="50%"><a href="skills/bela-broll/references/style-routing.md"><img src="skills/bela-broll/assets/styles/s02-apple-minimal-triptych.png" alt="B-roll 的 S02 简约贴纸风格参考图"></a><br><b>B-roll · 简约贴纸</b><br>随包风格参考图。可对照<a href="skills/bela-broll/references/style-routing.md">五种风格</a>为镜头选画法。</td>
</tr>
</table>

## 安装指南

先准备 Node.js 和 npm。仓库此前核对的 skills CLI 1.8.1 要求 Node.js ≥ 22.20.0，其他版本请查阅 [skills CLI 文档](https://github.com/vercel-labs/skills)。

只查看可安装的 Skill。

```bash
npx skills add belalee-ai/bela-skills --list
```

在当前项目给 Codex 安装剪辑 Skill。

```bash
npx skills add belalee-ai/bela-skills --skill bela-video-editing -a codex
```

一次安装剪辑和 B-roll 配画。

```bash
npx skills add belalee-ai/bela-skills --skill bela-video-editing --skill bela-broll
```

<details>
<summary>全局安装、全选和手动复制</summary>

全局安装到 Claude Code。

```bash
npx skills add belalee-ai/bela-skills --skill bela-hand-comic -a claude-code -g
```

选中全部 Skill，再选择安装目标。

```bash
npx skills add belalee-ai/bela-skills --skill '*'
```

`-y` 会跳过确认。`--all` 会选中全部 Skill 和全部 Agent 并跳过确认。完整参数见 [skills CLI 命令说明](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)。

如果无法运行 `npx`，可以浅克隆仓库并复制整个 Skill 目录，保留脚本、模板和参考图。下面以 Claude Code 项目级目录为例。

```bash
git clone --depth 1 https://github.com/belalee-ai/bela-skills.git /tmp/bela-skills
mkdir -p .claude/skills
cp -r /tmp/bela-skills/skills/bela-hand-comic .claude/skills/
```

</details>

## 使用前要准备什么

安装会带来说明、脚本和随包资源。外部软件、账号、API 密钥和生成额度需要另备。

| Skill | 使用前确认 |
| --- | --- |
| `bela-video-editing` | 作者的个人剪辑流程。确认自己的素材、参考视频和工具。按交付方式准备 FFmpeg、动效工具或可编辑时间轴所需的 MCP。需要章节进度条时另装 `bela-jindutiao`。 |
| `bela-broll` | 准备口播或分镜。按所需的静帧、拼贴或动画选择[制作工具](skills/bela-broll/references/backend-routing.md)。 |
| `bela-jindutiao` | 准备唯一的口播音频、词级时间和工程参数。编辑工程以 ChatCut 为主。 |
| `bela-hand-comic`、`bela-ip-pic` | 图片生成或编辑能力。前者支持自定义角色，后者专用于作者的贝拉角色。 |
| `bela-videoframe-art` | Python ≥ 3.9、Pillow、FFmpeg 和 ffprobe。生成艺术图另需可编辑本地参考图的工具。 |
| `bela-app-icon-picker` | Python 3 和 Pillow。使用 App Store 来源时需要联网。 |
| `bela-draw-your-font` | Node.js ≥ 18。首次运行可能要联网下载 CLI，字体在本地生成。改编自 [Danilo Znamerovszkij 的 draw-your-font](https://github.com/danilo-znamerovszkij/draw-your-font)，保留 [MIT 许可](skills/bela-draw-your-font/LICENSE)。 |
| `bela-wechat-channel-video-download-and-analysis` | 红狐与乔木两种下载器选其一。红狐使用自己的 API Key，把分享链接交给红狐。乔木优先通过本机微信获取。压缩用 FFmpeg，完整拆解另需 Whisper 和 Hypit，写入飞书时再准备飞书 CLI。[安装与配置](skills/bela-wechat-channel-video-download-and-analysis/references/setup-and-updates.md) |
| `bela-tiny-png` | TinyPNG API 密钥和 Python 依赖。运行时会上传待处理的图片，请留意账号配额。 |

视频号下载与拆解会把下载器、保存方式和目录记在 `~/.bela-skills-config/bela-wechat-channel-video-download-and-analysis.config`。可以说「仅这次用红狐」临时切换，或用「以后都用乔木」「忘记下载器」更改偏好。云电脑如会清空主目录，可将持久卷挂载到 `~/.bela-skills-config/`。

## 给 AI Agent 的协议

1. 先读 [`skills.json`](skills.json) 中的 `name`、`title`、`summary`、`category` 和 `path`。需求不明确时，按任务推荐 1–3 个候选，说明差别。
2. 进入目标项目目录，运行 `npx skills add belalee-ai/bela-skills --skill <name>`。非交互安装时指定名称和目标 Agent。用户需要全局安装时才加 `-g`。
3. 无法运行 `npx` 时，按[安装指南](#安装指南)复制完整的 `skills/<name>/` 目录。
4. 核对安装位置的 `SKILL.md` 和随包资源，说明哪些功能仍需配置或实测，提醒用户重开会话。

## 目录与维护

对外分发的 Skill 放在 `skills/<name>/`，目录名与 YAML `name` 一致。新增、改名或下架时，同步更新 README、[机器目录](skills.json)、[网站分组](skills.sh.json) 和[迁移清单](MIGRATION.md)。八类分类中，网站只列有可安装 Skill 的分组。

`.agents/skills/` 下的 `find-skills`、`skill-creator` 和 `darwin-skill` 供维护者检索、编写和验收使用。详见[维护规范](AGENTS.md)与[项目决策](MEMORY.md)。

---

**English** · Bela’s ten Agent Skills cover video editing, illustration, WeChat Channels analysis, fonts, icons and image compression. Install with `npx skills add belalee-ai/bela-skills --skill <name>`. See [`skills.json`](skills.json) for names and paths.
