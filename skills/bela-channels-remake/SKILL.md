---
name: bela-channels-remake
description: "贝拉视频号复刻策划（录制前）：拿本地或飞书里已拆解的参考视频号，按它的话术逻辑和节奏写 Lidali 自己的口播稿，并出一张逐句镜头表（哪句复用对方哪段素材、哪句要找新素材、哪里做数字对比或冲击花字）。用户选择复刻、说复刻这条视频号、写复刻稿、出镜头表时使用。录完口播后的剪辑交给 bela-video-editing 及其视频号分支 channels.md。收录于 bela-skills。"
metadata:
  version: "0.1.0"
  created: "2026-11-03"
  source_case: "1102 哈萨比斯七个 AGI 判断"
---

# 贝拉视频号复刻策划

把参考视频号变成 Lidali 能直接录的口播稿 + 剪辑能直接照着铺的镜头表。只服务 Lidali 本人的视频号。

## 在整条链路里的位置

| 顺序 | 做什么 | Skill |
|---|---|---|
| ① 拆解 | 下载参考视频、Hypit 分析、保存到本地或飞书 | `bela-wechat-channel-video-download-and-analysis` |
| ② **复刻策划** | 口播稿 + 镜头表 + 素材准备 | **本 Skill** |
| ③ 录口播 | Lidali 自己录 | — |
| ④ 剪辑成片 | 粗剪、铺素材、字幕、花字、音效、出片 | `bela-video-editing`（[视频号分支](../bela-video-editing/references/channels.md)） |

①结束时用户说要复刻，就从这里接。

## 输入

- 从上游交付目录取【视频】、【口播稿】和【视频拆解】。本地直接读两份 Markdown 和相对引用的配图。飞书归档中的拆解是在线文档，用 `lark-cli docs +fetch --doc <报告链接> --as user` 读取，视频和口播稿从对应文件读取。
- ①任务收据中记录的 Hypit 工作目录：`ANALYSIS.md`（整片怎么起作用）、`TIMELINE.md`（逐段时间、话术、画面）、`word-grids/`（带字的时间网格）、`source/` 原片。**有就直接用，不重新分析**。
- Lidali 这次的角度或要改的点（没有就按参考的主题走，开写前问一句）。

## 流程

1. **读懂参考**：读上游拆解报告和已有的 ANALYSIS / TIMELINE，按 Hypit 的改编方法（`~/.agents/skills/hypit/references/creation/transformations.md`）列出：段落顺序、每段时长、每段承担什么（钩子、权威、承诺、个人利益、升级、收束），以及参考里每个画面变化是在回应哪句话。
2. **核实事实**：参考里的数字、人物原话、事件时间，能找一手来源就找；找不到的不写成确定说法，标在稿末「待核实」。
3. **写口播稿**：用 `bela-spoken-script`，并读取用户提供的口播风格。段落顺序和每段时长跟参考一致，句子全部重写成 用户自己的表达。按 [录制提醒](references/recording-tips.md) 写好开头第一句（约 1 秒的问候或钩子）。
   - **共鸣、转折冲突、数字一定前置**：全片第一句和每段第一句，从 [经典短句与前置规则](references/hook-phrases.md) 里挑能引发共鸣、制造反差或带数字的说法开头，数字放在句子前半截。删掉参考里没出处的数字或夸张说法时，要保留同等强度的反应和冲突感，不能写平。
4. **出镜头表**：逐句写，格式见 [镜头表](references/shot-plan.md)。每句都要有画面来源，规则：
   - 先复用参考视频里的**视频**素材（记参考原片秒数）；AI 静帧、照片、糊画面不算。
   - 提到的真人要有本人真实视频（演讲、采访、纪录片），写清去哪找。
   - 参考没有的，写搜索方向（YouTube 关键词 / Mixkit 主题）或「自制动效」。
   - 数据对比、「最 / 第一 / 首家 / 快 N 倍」标为**冲突点**，写清用哪种花字或对比动效。现行选型见 [`bela-video-editing/references/`](../bela-video-editing/references/)（视频号分支 [channels.md](../bela-video-editing/references/channels.md)）。旧版花字表仍可在已归档目录 `bela-channels-recut/references/visual-system.md` 查阅，不作为现行入口。
   - 每 2–3 秒一个画面变化点，前后不重复。
5. **预下载素材**（用户同意后）：按 [`bela-video-editing/references/`](../bela-video-editing/references/) 的现行选材规则准备并统一格式，放进 `{工程目录}/素材/`，来源记 `素材/来源.md`。选镜与缺口见 [channels-montage-review.md](../bela-video-editing/references/channels-montage-review.md)。已归档的 `bela-channels-recut/references/material-sourcing.md` 只保留历史下载细节，不作为现行入口。
6. **交付并停下**：把口播稿、镜头表、待核实项给用户；用户录完再进 ④。不替用户录音，不用 AI 配音冒充本人。

## 交付位置

- 口播稿保存到用户当前项目，维护一份现行稿。
- 镜头表和素材保存到当前项目对应目录。
- 飞书：当次要求才回填，没写入就标「待同步」。

## 自我进化

用户对稿子、镜头表的纠正记进 [复盘日志](references/review-log.md)。剪辑侧每日复盘读 `bela-video-editing` 的 [daily-review.md](../bela-video-editing/references/daily-review.md)。
