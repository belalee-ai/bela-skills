---
name: bela-channels-recut
description: "【已归档/合并至 bela-video-editing】原视频号固定模板剪辑入口（2026-12-02 起停用固定模板）。新视频号剪辑请直接调用 bela-video-editing；仅当用户明确要求复用旧版 1124 CRT 电视关机闭幕组件或排查历史模板工程时查阅。收录于 bela-skills。"
metadata:
  version: "0.4.1-deprecated"
  created: "2026-11-03"
  updated: "2026-12-08"
  source_case: "1124 黄仁勋回归（历史归档）；新片统一归口 bela-video-editing"
---

# 贝拉视频号剪辑（已合并至总入口 `bela-video-editing`）

> **路由变更通知（2026-12-02 生效）**：为消除连续套壳导致的 AI 模板味与视觉疲劳，原 `bela-channels-recut` 固定外壳已停用。**所有视频号剪辑新任务请直接读取并遵循 [bela-video-editing](../bela-video-editing/SKILL.md) 及 [视频号分支](../bela-video-editing/references/channels.md)**。

本目录仅保留以下历史参考与可复用原子组件：

- **CRT 电视关机闭幕组件与三联音效**：`template/src/Main.tsx` 中的 `6px` 蓝白亮边合拢闭幕动画与 `whoosh + bass-hit-short + blip` 三联音（正片期间黑幕须保持 `opacity: 0` 防微光溢出）。
- **历史辅助脚本与排错**：`scripts/rough_cut.py` 以及 [Remotion 坑](references/remotion-pitfalls.md)、[素材来源](references/material-sourcing.md)。（本地实验性 `scan_repeats.py` / 额外 sfx 未入库，不算现役能力。）
- **禁止行为**：严禁把本目录旧 `visual-system.md` 中的常驻黑点阵框、固定双行顶部标题或荧光绿模板自动套用到新视频上。
