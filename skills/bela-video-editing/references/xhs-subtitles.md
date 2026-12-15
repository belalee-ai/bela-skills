# 小红书口播字幕规范

> **现行默认（2026-12-11 用户拍板锁定 · 小红书专属）**：无外部对标时，小红书竖屏（`1080×1920`）统一采用 **`42px` 端正纯白 `PingFang SC Semibold`（`font-weight: 600`）**（无斜体、无底条、不每句重点词变色；标准样张存放在 `小红书分镜工程/assets/xhs_subtitle_standard.png`）；有明确参考片时按当次参考自由定调，不强套。

## 1. 默认起点

- **字体与字号**：端正无斜体 `PingFang SC` Semibold（`font-weight: 600`，`42px`，`letter-spacing: 1px`；HTML/CSS 用 `'PingFang SC', 'Noto Sans SC', sans-serif`，Python/PIL 调用系统完整 `PingFang.ttc` `index=11`，**严禁使用残缺子集字体或用 `STHeiti` 替代**）。
- **视觉样式**：纯白 `#FFFFFF` + `paint-order: stroke fill` 极细外描边（`1px rgba(10,10,14,0.72)`，绝不向内吃瘦白字）+ 柔和投影（`0 2px 8px rgba(0,0,0,0.68)`）；**无粉色底条、无厚重黑框、无斜体花哨感、不每句染重点色**。
- **排版与安全区**：严格**单行居中**，长句按自然语义与停顿拆为利落短句（不压扁字形、不硬塞两行）；避开人脸、核心操作证据与小红书底部 UI 遮挡区；专有名词保留正确拼写。

## 2. 历史备选（仅点名复刻时启用）

- **纤细得意黑无粉条版**：`42px SmileySans`（`font-weight: 400; font-synthesis: none` + `1px` 极细暗描边）。
- **早期大白话浅粉条版**：`SmileySans` 纯黑字 `#000000` + 浅粉平直横条（近似 `#FFDAE2`，样张 `assets/xhs-subtitles/reference.png`）。

## 3. 附加花字原则

- 花字只抓核心关键词、卡关键词出口毫秒触发，不把整句口播重复做卡；字体与色彩随当期画面氛围定，亮墙背景落于头顶留白区用深色实字，零霓虹发光。
