# bela-skills · 李贝拉的 Agent Skills

> 在 Agent 里说清这一步要什么，拿回能接着拍、剪、画或归档的结果。

李贝拉 Bela（AI 自媒体 / 产品经理）的 Agent Skill 合集。给做内容的人，也给帮他们干活的 Agent：按正在做的那一步安装，不必一次装全。

合集里 **24 个现行 Skill**，另有 **1 个已归档条目**仍会被安装器发现。覆盖选题、口播、剪辑、视觉和拆解归档，也有读书、回复、比价、压图。标准 `SKILL.md` 格式，用 [skills CLI](https://github.com/vercel-labs/skills) 安装。

[![skills.sh](https://skills.sh/b/belalee-ai/bela-skills)](https://skills.sh/belalee-ai/bela-skills)

[个人站点](https://belalee-website.vercel.app/) · [skills.sh 合集页](https://skills.sh/belalee-ai/bela-skills) · [机器目录 `skills.json`](skills.json)

## 目录

- [30秒上手](#30秒上手)
- [全景一览](#全景一览)
- [按需求找 Skill](#按需求找-skill)
- [案例](#案例)
- [分类目录](#分类目录)
- [安装指南](#安装指南)
- [使用前要准备什么](#使用前要准备什么)
- [给 AI Agent 的协议](#给-ai-agent-的协议)
- [这些先别装](#这些先别装)
- [目录与维护](#目录与维护)

## 30秒上手

把这句话发给你的 Agent：

> 读 https://github.com/belalee-ai/bela-skills 的 README 和 skills.json。按我的需求从现行 Skill 里推荐 1–3 个并安装。`bela-channels-recut` 已归档，不要当默认项；新视频号成片用 `bela-video-editing`。

自己动手，先装最常用的一条（口播稿）：

```bash
npx skills add belalee-ai/bela-skills --skill bela-spoken-script
```

想勾选再装，在目标项目目录运行：

```bash
npx skills add belalee-ai/bela-skills
```

需要 Node.js 与 npm。当前文档核对的 skills CLI 1.8.1 要求 Node.js ≥ 22.20.0，用满足要求的 Node.js LTS；后续以 [CLI 项目](https://github.com/vercel-labs/skills) 为准。交互终端里用空格勾选、回车确认，再选 Agent 和项目级或全局。Agent 代跑时经常是非交互模式，这时必须带 `--skill`。

装好后直接说任务，例如：「用 bela-spoken-script，把这段体验整理成 45 秒能直接录的口播。」

## 全景一览

八类分类保持不变。下表的「现行」是推荐安装范围；已归档的 1 条另计，不进默认示例。

| 分类 | 现行 | 这一类做什么 |
| --- | --- | --- |
| [视频制作](#视频制作) | 2 | 剪口播、接已有工程、配 B-roll。新视频号成片走 `bela-video-editing` |
| [选题与口播](#选题与口播) | 2 | 决定这周拍什么，写成能直接录的稿 |
| [动效与视觉](#动效与视觉) | 11 | 封面、漫画、章节条、文字动效、角色视觉 |
| [拆解与归档](#拆解与归档) | 4 | 拆视频号或小红书，把长文收进飞书 |
| [阅读与沟通](#阅读与沟通) | 2 | 写一句能说出口的回复，或把厚书收成一页导览 |
| [开发与发布](#开发与发布) | 1 | 把项目写成别人看得懂、装得上的 GitHub 说明 |
| [日常实用工具](#日常实用工具) | 2 | 购物车怎么拆单，本地图片怎么压小 |
| [信息简报](#信息简报) | 0 | 职位日报和 AI 日报已下架，只留历史版本 |

另外 1 条 [`bela-channels-recut`](#已归档) 仍在仓库里，状态是已归档。机器可读目录在 [`skills.json`](skills.json)，Agent 先读它，不要靠猜名字。

## 按需求找 Skill

| 你想做的事 | 用这个 |
| --- | --- |
| 剪一条小红书或视频号（口播、录屏、已有工程） | [`bela-video-editing`](skills/bela-video-editing/SKILL.md) |
| 按口播节点补画面 | [`bela-broll`](skills/bela-broll/SKILL.md) |
| 把选题或旧稿改成能录的口播 | [`bela-spoken-script`](skills/bela-spoken-script/SKILL.md) |
| 排这周的小红书选题 | [`bela-topic-picker`](skills/bela-topic-picker/SKILL.md) |
| 下载一条视频号，并做出带图拆解 | [`bela-wechat-channel-video-download-and-analysis`](skills/bela-wechat-channel-video-download-and-analysis/SKILL.md) |
| 参考视频号的节奏和配色，写口播稿和 A/B 轨视觉编排表（作者工作流） | [`bela-channels-remake`](skills/bela-channels-remake/SKILL.md) |
| 拆小红书单篇、多篇或博主主页 | [`bela-xhs-analysis`](skills/bela-xhs-analysis/SKILL.md) |
| 把 X、公众号或博客长文收进飞书 | [`bela-article-collection`](skills/bela-article-collection/SKILL.md) |
| 做章节进度条，并决定要不要人物叠层 | [`bela-jindutiao`](skills/bela-jindutiao/SKILL.md) |
| 进度条已经确定要用贝拉这个角色 | [`bela-progress-companion`](skills/bela-progress-companion/SKILL.md)（先经 `bela-jindutiao`） |
| 还没想好用哪种动效 | [`bela-motion-director`](skills/bela-motion-director/SKILL.md) |
| 复用 001–030 文字动效源码 | [`bela-text-motion-library`](skills/bela-text-motion-library/SKILL.md) |
| 做小红书封面 | [`bela-ai-xhs-cover-director`](skills/bela-ai-xhs-cover-director/SKILL.md) |
| 做视频号真人封面 | [`bela-wechat-cover`](skills/bela-wechat-cover/SKILL.md) |
| 画手绘漫画、知识卡、流程图 | [`bela-hand-comic`](skills/bela-hand-comic/SKILL.md) |
| 从视频里抽一帧，做成可追溯的艺术图 | [`bela-videoframe-art`](skills/bela-videoframe-art/SKILL.md) |
| 用作者的贝拉小人物出镜 | [`bela-ip-pic`](skills/bela-ip-pic/SKILL.md) |
| 把手写字照片做成可安装字体 | [`bela-draw-your-font`](skills/bela-draw-your-font/SKILL.md) |
| 要某个 App 的官方图标 | [`bela-app-icon-picker`](skills/bela-app-icon-picker/SKILL.md) |
| 厚书先看全貌，再读回原书 | [`bela-one-page-book`](skills/bela-one-page-book/SKILL.md) |
| 按关系和场合写一句能说出口的回复 | [`bela-tactful-replies`](skills/bela-tactful-replies/SKILL.md) |
| 看购物车截图，算拆单和到手价 | [`bela-cart-savings-advisor`](skills/bela-cart-savings-advisor/SKILL.md) |
| 批量压缩、缩放、转格式 | [`bela-tiny-png`](skills/bela-tiny-png/SKILL.md) |
| 给 Skill 或小工具写 GitHub 发布说明 | [`bela-github-publish`](skills/bela-github-publish/SKILL.md) |
| 明确要查旧版 CRT 闭幕或历史视频号模板 | [`bela-channels-recut`](skills/bela-channels-recut/SKILL.md)（已归档，见下） |

一条内容可以这样串：先选题、写口播，录完交给 `bela-video-editing`，需要时再加 B-roll、文字动效和章节条。研究参考内容时，先拆视频号或小红书，再决定是否借鉴结构。

## 案例

下面的图都在本仓库里，是对应 Skill 文档里已经说明过的成图、预览或界面截图。本合集没有单独的在线播放站，也不在这里报安装量或星标。

<table>
<tr>
<td width="50%"><a href="skills/bela-hand-comic/docs/diagram-demos.md"><img src="skills/bela-hand-comic/docs/images/demo-flowchart.webp" alt="手绘漫画示例：白底墨线流程图，标题是把角色设计出来"></a><br><b>手绘漫画 · 流程图</b><br>随包示例成图，讲步骤、判断和返工。图库说明见 <a href="skills/bela-hand-comic/docs/diagram-demos.md">diagram-demos.md</a>。</td>
<td width="50%"><a href="skills/bela-hand-comic/docs/diagram-demos.md"><img src="skills/bela-hand-comic/docs/images/demo-simple-knowledge-card.webp" alt="手绘漫画示例：简约知识卡，讲解 Jev 在应用中的一层位置"></a><br><b>手绘漫画 · 简约知识卡</b><br>作者 JEV 系列成图的复用。卡片是一种接法示意，不是软件截图，用这个 Skill 也不需要安装 Jev。</td>
</tr>
<tr>
<td width="50%"><a href="skills/bela-jindutiao/SKILL.md"><img src="skills/bela-jindutiao/assets/preview.png" alt="章节进度条静态预览：三章从左向右填充。图内写明合成时间、无音频、无人物、非 ChatCut 成片截图"></a><br><b>章节进度条 · 静态预览</b><br>图内原文：合成时间、无音频、无人物、非 ChatCut 成片截图。真实进度要按录好的口播校时。</td>
<td width="50%"><a href="skills/bela-one-page-book/docs/screenshots.md"><img src="skills/bela-one-page-book/docs/images/theme-matisse.jpg" alt="一页读书马蒂斯主题首屏，书名是纳瓦尔宝典"></a><br><b>一页读书 · 马蒂斯首屏</b><br>2026-09-21 本地书架原型的风格对照，不是当前便携模板的验收截图。五种主题见 <a href="skills/bela-one-page-book/docs/screenshots.md">screenshots.md</a>。</td>
</tr>
</table>

同一批仓库里还能打开这些实拍或样张：

| 看什么 | 它是什么 |
| --- | --- |
| [PDF 划线与笔记](skills/bela-one-page-book/docs/images/pdf-annotation-note.png) | 0.2 便携版在 2026-09-22、macOS 内置 Chromium 上的操作截图。步骤见 [pdf-annotations.md](skills/bela-one-page-book/docs/pdf-annotations.md) |
| [产品思路三张图](skills/bela-one-page-book/README.md) | 阅读需求、一次阅读怎么接起来、功能怎么配合 |
| [B-roll 风格参考 s02](skills/bela-broll/assets/styles/s02-apple-minimal-triptych.png) | `style-routing.md` 里的风格参考样张，不是某条已发布成片的截图 |
| [手绘漫画完整图库](skills/bela-hand-comic/docs/diagram-demos.md) | 流程图、对比表、结构图、时间线、水彩场景 |
| [视频号封面参考](skills/bela-wechat-cover/references/) | 随包参考图。Skill 写明场景随主题变，不要每次都套同一张机房构图 |

公开页面，打开即可核对（查询日 2026-12-08）：

| 页面 | 实际是什么 |
| --- | --- |
| [skills.sh/belalee-ai/bela-skills](https://skills.sh/belalee-ai/bela-skills) | 合集安装页。网站分组读默认分支的 `skills.sh.json`，收录和缓存会延迟，页上的旧文案或条目数以本仓库为准 |
| [belalee-website.vercel.app](https://belalee-website.vercel.app/) | 作者个人站（AI 产品经理介绍、文章和实验室卡片）。那些卡片不是本合集的 Skill 演示 |
| [bela-hand-comic](https://github.com/belalee-ai/bela-hand-comic) | 手绘漫画并入合集前的公开仓库 |
| [bela-One-page-book](https://github.com/belalee-ai/bela-One-page-book) | 一页读书并入合集前的公开仓库 |
| [bela-videoframe-art](https://github.com/belalee-ai/bela-videoframe-art) | 视频帧艺术化并入合集前的公开仓库 |
| [bela-video-editing-workflow-bundle](https://github.com/belalee-ai/bela-video-editing-workflow-bundle) | 早先的剪辑组合包。现行入口是本仓库的 `bela-video-editing` |

还没有、因此本页不放的东西：整片成片的公开播放页、一页读书当前便携模板的新截图（文档自己标着待补）、会动的首页短片。有真实成片或新截图后，再补进这一节。

## 分类目录

名称链到 `SKILL.md`。安装命令集中在[安装指南](#安装指南)，这里不重复贴 24 条。

### 视频制作

| Skill | 你会拿到 |
| --- | --- |
| [个人剪辑 2.0 · `bela-video-editing`](skills/bela-video-editing/SKILL.md) | 小红书与视频号剪辑的现行总入口。按需要交付口播成片、动效片段或可编辑时间轴，交付前检查画面。 |
| [B-roll 配画 · `bela-broll`](skills/bela-broll/SKILL.md) | 按口播节点设计补充画面，含风格参考、人物连续性和分阶段验收。 |

### 已归档

| Skill | 什么时候才打开 |
| --- | --- |
| [视频号剪辑（已归档） · `bela-channels-recut`](skills/bela-channels-recut/SKILL.md) | 已合并进 `bela-video-editing`。只在明确要查旧版 CRT 电视关机闭幕或历史模板时打开。新片用上面的个人剪辑，安装示例里不包含这一条。 |

### 选题与口播

| Skill | 你会拿到 |
| --- | --- |
| [口播稿 · `bela-spoken-script`](skills/bela-spoken-script/SKILL.md) | 把选题或已有稿改成能直接录的口播。只交稿，不自动开剪。 |
| [小红书选题 · `bela-topic-picker`](skills/bela-topic-picker/SKILL.md) | 按账号方向和真实使用证据，排出能拍的选题。 |

### 动效与视觉

| Skill | 你会拿到 |
| --- | --- |
| [文字动效库 · `bela-text-motion-library`](skills/bela-text-motion-library/SKILL.md) | 从 001–030 里选一条文字动效，生成可编辑叠层载荷。载荷还不等于已经放进工程。 |
| [章节进度条 · `bela-jindutiao`](skills/bela-jindutiao/SKILL.md) | 为口播或录屏做章节进度条，并决定要不要人物叠层；时间按真实口播对齐。 |
| [进度条搭子 · `bela-progress-companion`](skills/bela-progress-companion/SKILL.md) | 已经确认进度条要用贝拉这个角色时，做角色动作和可编辑叠层。 |
| [Vibe Motion 动效导演 · `bela-motion-director`](skills/bela-motion-director/SKILL.md) | 根据参考视频选动效方案，制作样片并检查关键帧。 |
| [贝拉小人物 IP · `bela-ip-pic`](skills/bela-ip-pic/SKILL.md) | 围绕作者的贝拉小人物和随包参考，做保持身份的手绘视觉。作者 IP 专用。 |
| [小红书封面 · `bela-ai-xhs-cover-director`](skills/bela-ai-xhs-cover-director/SKILL.md) | 按内容类型和证据设计封面，保住小图上的阅读焦点。 |
| [视频号封面 · `bela-wechat-cover`](skills/bela-wechat-cover/SKILL.md) | 先出标题方案，确认后生成并检查 3:4 真人封面。 |
| [手绘漫画 · `bela-hand-comic`](skills/bela-hand-comic/SKILL.md) | 把概念、故事或流程画成手绘漫画、知识卡和图示。 |
| [视频帧艺术化 · `bela-videoframe-art`](skills/bela-videoframe-art/SKILL.md) | 从指定视频抽帧，选定参考帧和风格后生成艺术图。 |
| [App 图标提取 · `bela-app-icon-picker`](skills/bela-app-icon-picker/SKILL.md) | 从本机应用或 App Store 取出官方图标，输出 1024px、透明背景、iOS 圆角 PNG。 |
| [手写字转字体 · `bela-draw-your-font`](skills/bela-draw-your-font/SKILL.md) | 从手写字照片生成可安装的 TTF，也可导出 WOFF、WOFF2 和 CSS。 |

### 拆解与归档

| Skill | 你会拿到 |
| --- | --- |
| [视频号下载与拆解 · `bela-wechat-channel-video-download-and-analysis`](skills/bela-wechat-channel-video-download-and-analysis/SKILL.md) | 下载视频号成片，校对口播并做带图拆解，存到本地或飞书。 |
| [视频号对标复刻 2.0 · `bela-channels-remake`](skills/bela-channels-remake/SKILL.md) | 拆解参考视频的节奏和三色配色，写出可直接录制的口播稿和 A/B 轨视觉编排表（作者工作流）。录完交给 `bela-video-editing`。 |
| [小红书笔记拆解 · `bela-xhs-analysis`](skills/bela-xhs-analysis/SKILL.md) | 拆解单篇、多篇或博主主页，按抓到的真实内容整理结构和可复用点。 |
| [长文采集归档 · `bela-article-collection`](skills/bela-article-collection/SKILL.md) | 采集 X、公众号或博客长文，保留原图和原文链接，英文译成中文，确认分类后写入飞书知识库。 |

### 阅读与沟通

| Skill | 你会拿到 |
| --- | --- |
| [高情商回复 · `bela-tactful-replies`](skills/bela-tactful-replies/SKILL.md) | 按关系、目的和场合，给可以直接说出口的回复。 |
| [一页读书 · `bela-one-page-book`](skills/bela-one-page-book/SKILL.md) | 根据原书生成梗概、脑图和能回到出处的阅读路线。 |

### 开发与发布

| Skill | 你会拿到 |
| --- | --- |
| [GitHub 发布 · `bela-github-publish`](skills/bela-github-publish/SKILL.md) | 为 Skill、应用或工具准备 README、真实截图和安装说明。 |

### 信息简报

这一类现在没有现行 Skill。[职位日报和 AI 日报的历史版本](MIGRATION.md#历史版本)只用于找回旧文件。

### 日常实用工具

| Skill | 你会拿到 |
| --- | --- |
| [购物车比价 · `bela-cart-savings-advisor`](skills/bela-cart-savings-advisor/SKILL.md) | 从购物车截图整理优惠、拆单和预计到手价。 |
| [图片压缩 · `bela-tiny-png`](skills/bela-tiny-png/SKILL.md) | 用 TinyPNG API 批量压缩、缩放和转换图片格式。 |

## 安装指南

默认用 `npx`，可以交互勾选，也可以一次指定一个或多个 Skill。`npx` 是第一安装方式；克隆仓库只作为不能跑 CLI 时的备用。

```bash
npx skills add belalee-ai/bela-skills --skill bela-spoken-script
```

一次装两条：

```bash
npx skills add belalee-ai/bela-skills --skill bela-spoken-script --skill bela-video-editing
```

装 B-roll 和它常一起用的剪辑入口：

```bash
npx skills add belalee-ai/bela-skills --skill bela-broll --skill bela-video-editing
```

<details>
<summary>更多命令：指定 Agent、全局安装、查看列表、全部选中、git clone 备用</summary>

指定到当前项目的 Codex：

```bash
npx skills add belalee-ai/bela-skills --skill bela-spoken-script -a codex
```

全局安装到 Claude Code：

```bash
npx skills add belalee-ai/bela-skills --skill bela-spoken-script -a claude-code -g
```

只看可安装条目：

```bash
npx skills add belalee-ai/bela-skills --list
```

选中全部名称，再自己选安装目标：

```bash
npx skills add belalee-ai/bela-skills --skill '*'
```

`--skill '*'` 和 `--all` 会把已归档的 `bela-channels-recut` 一起选上。要现行 Skill 时，用交互勾选并跳过归档组，或显式写出名称。`-y` 会跳过确认；`--all` 会选中全部 Skill 和全部 Agent 并跳过确认。完整参数见 [skills CLI 文档](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)。

不能使用 `npx` 时，再浅克隆并把**整个** Skill 目录拷进当前 Agent 的 skills 目录。下面是 Claude Code 项目级目录的例子；Codex、Cursor 等换成各自的目录。只拷 `SKILL.md` 会缺参考、脚本和图片。

```bash
git clone --depth 1 https://github.com/belalee-ai/bela-skills.git /tmp/bela-skills
mkdir -p .claude/skills
cp -r /tmp/bela-skills/skills/bela-spoken-script .claude/skills/
```

</details>

安装目标支持 Codex、Claude Code 等 Agent，交互安装时按提示选择。某个 Skill 有没有在特定客户端跑通，以该 Skill 自己的说明为准。skills.sh 合集页复制出来的也是同一条 `npx skills add belalee-ai/bela-skills`，勾选发生在终端里。

## 使用前要准备什么

装上 Skill 得到的是说明、脚本和随包资源。外部软件、账号、API key 和其他 Skill 要按各篇说明另备。能安装，不等于已经连上飞书、剪辑器或生图。

| Skill / 场景 | 使用前确认 |
| --- | --- |
| `bela-video-editing` | 按任务使用 ChatCut 等工具。要章节进度条时另装 `bela-jindutiao`。其余见它的工具清单。 |
| `bela-spoken-script` | 可以单独写稿。继续做视频时再配合 `bela-video-editing`。 |
| `bela-channels-remake` | 作者的录前策划。录完交给 `bela-video-editing`，不交给已归档的 recut。 |
| `bela-progress-companion` | 先用 `bela-jindutiao` 决定要不要这个角色。随包有角色素材、分层模板和动作参考。 |
| `bela-wechat-cover` | 标题和版式可以先写。出图需要图片工具和当次真人照片。DBS 标题库可选。 |
| `bela-ip-pic` | 围绕作者的 Bela 角色与随包参考。 |
| `bela-wechat-channel-video-download-and-analysis` | 首次下载推荐红狐（`wechat-video-downloader`，把分享链接交给红狐，用自己的 API Key），也可选乔木（`qiaomu-download`，优先走本机微信）。选定后会记住。只准备所选下载器。下载后用 FFmpeg 压缩；完整拆解另要 Whisper 和 Hypit。选飞书时再准备飞书 CLI。[安装与配置](skills/bela-wechat-channel-video-download-and-analysis/references/setup-and-updates.md) |
| `bela-xhs-analysis` | 需要能读到笔记内容的工具或 Python 路径。要登录态时用自己的账号。 |
| `bela-article-collection` | 公众号和博客用 `baoyu-url-to-markdown`，X 用 `baoyu-danger-x-to-markdown`。首次采集会按当前宿主执行 `npx skills add JimLiu/baoyu-skills --skill …`。另备 Bun 和 Chrome/Chromium；飞书写入用 `lark-cli`，并要有目标知识库权限。[步骤](skills/bela-article-collection/SKILL.md) · [宝玉采集工具](https://github.com/JimLiu/baoyu-skills) |
| `bela-tiny-png` | 需要 TinyPNG API key 和 Python 依赖。运行时会上传图片，注意配额。 |
| `bela-draw-your-font` | 需要 Node.js ≥ 18。字体在本地生成。改编自 [Danilo Znamerovszkij 的 draw-your-font](https://github.com/danilo-znamerovszkij/draw-your-font)，保留 MIT 许可。 |
| 漫画、封面、IP、视频帧 | 需要当前环境里的图片生成或编辑能力。安装 Skill 本身不提供生图额度。 |

视频号下载与拆解会把下载器、保存方式和目录记在 `~/.bela-skills-config/bela-wechat-channel-video-download-and-analysis.config`。可以说「这次用红狐」临时换，或「以后都用乔木」「忘记下载器」改偏好。云电脑若会清空主目录，把持久卷挂到 `~/.bela-skills-config/` 才能留下这些选择。

## 给 AI Agent 的协议

用户让你安装或挑选本合集里的 Skill 时：

1. 先读仓库根目录的 [`skills.json`](skills.json)。用里面的 `name`、`title`、`summary`、`category`、`path`。有 `status: "archived"` 的条目不要默认安装。
2. 用 `npx skills add belalee-ai/bela-skills --skill <name>` 安装。非交互环境必须带 `--skill`。用户只给某个项目用时，在该项目目录执行，或按用户指定的 Agent 加上 `-a`。需要全局时才加 `-g`。
3. 需求含糊时，先对照上面的[按需求找 Skill](#按需求找-skill)，给出 1–3 个候选和差别，让用户选。不要默装全部。
4. 新的视频号剪辑安装 `bela-video-editing`。只有用户明确要旧版 1124 CRT 闭幕或历史模板时，才安装 `bela-channels-recut`。
5. `--skill '*'` 和 `--all` 会带上归档条目。用户要「全部现行」时，逐个列出 `status` 不是 `archived` 的名称。
6. 不能跑 `npx` 时，再 `git clone` 本仓库，把 `skills/<name>/` 整目录（含 `references/`、`scripts/`、`assets/`）复制到该 Agent 的 skills 目录。不要只复制 `SKILL.md`。
7. 确认目标目录里有 `SKILL.md`，再提醒用户重开一轮会话。
8. `.agents/skills/` 里的 `find-skills`、`skill-creator`、`darwin-skill` 是维护这个仓库用的，不在对外安装目录里。

## 这些先别装

- **`bela-channels-recut` 已归档。** 新视频号成片用 `bela-video-editing`。skills.sh 上它在单独一组「已归档（勿默认安装）」，不在「视频制作」组里。
- **已经下架的日报、选题草案和 Skill 体检**不在当前安装列表里。文件在[历史版本](MIGRATION.md#历史版本)。
- **仓库维护用的三个 Skill**（`find-skills`、`skill-creator`、`darwin-skill`）在 `.agents/skills/`，给维护者在本仓库里用，不是这个合集对外分发的 24 个。

## 目录与维护

```text
bela-skills/
├── skills/
│   └── bela-<name>/
│       ├── SKILL.md
│       └── ...              # 该 Skill 自己的脚本、参考和资源
├── skills.json              # 机器可读目录（Agent 先读）
├── skills.sh.json           # skills.sh 网站分组
├── README.md
├── AGENTS.md                # 维护规范
├── MEMORY.md                # 已确认的长期决定
└── MIGRATION.md             # 旧仓库与下架说明
```

对外分发的 Skill 在 `skills/<name>/`，目录名和 YAML `name` 一致。`npx skills` 直接读这些目录，不需要根 npm 包。`skills.json` 是目录索引，不是安装器配置。

新增或改名时，同时改 README、`skills.json` 和 `skills.sh.json`。维护者准备新增 Skill 时，先用仓库内的 `find-skills` 比较，再按 [AGENTS.md](AGENTS.md) 用 `skill-creator` 编写、用 `darwin-skill` 验收。

[维护规范](AGENTS.md) · [项目决策](MEMORY.md) · [迁移清单](MIGRATION.md)

---

**English**: This repo is 李贝拉 Bela's Agent Skill collection for content work: topics, spoken scripts, editing, visuals, teardowns, plus a few reading and everyday tools. Install with `npx skills add belalee-ai/bela-skills` or `npx skills add belalee-ai/bela-skills --skill <name>`. Twenty-four skills are current. `bela-channels-recut` is archived; new WeChat Channels edits use `bela-video-editing`. Agents should read [`skills.json`](skills.json) before installing. Images in this README are files already in the repo, with the captions those docs already give them.
