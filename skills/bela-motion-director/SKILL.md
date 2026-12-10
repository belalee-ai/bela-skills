---
name: bela-motion-director
description: "为 Bela 的短视频、Vibe Motion 动效盘点、B-roll 零件、开场与转场提供参考驱动选型与可自审 demo 实现。覆盖 HyperFrames、Remotion、GSAP、mg-styles 与真实录屏；优先以参考视频定质感、优先 2D Canvas 模拟 3D 防爆内存、交付前强制关键帧自审。用户说做动效、复刻动效、把字或界面动起来、做转场或选动效方案时使用。收录于 bela-skills。"
---

# Bela 动效导演 2.0（Vibe Motion 范式）

## 核心原则

1. **参考优于空想**：「给一条参考视频或一个开源动效骨架」永远胜过纯文字描述。已有参考视频/仓库时直接拆解其色板、缓动曲线、空间构图与运动节奏；无参考时优先从本地 `mg-styles`（15 种纯代码动效库）、[references/effect-menu.md](references/effect-menu.md) 或已确认的 [奶油玫瑰粉口播动效](references/cream-rose-spoken-motion.md) 给 2–3 个具象方向，不抛冗长选择菜单。
2. **2D 画布优先，保护内存与帧率**：不同画法决定不同质感（2D Canvas 几何/像素/图表、DOM+弹簧界面卡、着色器颗粒折射、3D 空间）。**优先用 2D Canvas / SVG / CSS 3D 变换数学模拟棱镜、景深与光泽质感，避免在同一条视频里并发开启多个重型 WebGL/Three.js 画布导致爆内存**；渲染时严格**一次只渲一条**。
3. **真实操作用录屏，动效只做放大与解释**：绝不用假 UI 伪造真实软件操作结果；已指定明确效果时直接实现一个优先 demo，不重复输出大菜单。

## 工具最短选型

详细边界见 [references/tool-selection.md](references/tool-selection.md)；需接回剪辑母版时对照 `bela-video-editing` 阶段流：

- **网页审美盘点 / 60fps 纯代码动效片 / 透明叠层零件**：优先 `HyperFrames`（CLI 已就绪：`hyperframes`）或本地 `mg-styles` 骨架。
- **与口播词轴强绑定的数据大卡 / 整片确定性合成**：优先 `Remotion`。
- **单卡快速交互预览**：`GSAP` HTML demo。
- **一镜到底连续形变**：按需调用 `onetake`；单镜头运镜配方按需参考 `video-shotcraft`；弹簧跟手质感按需参考 `apple-design`。

## 交付前强制看图自审（Self-QA Gate）

初版 demo 或片段渲染完成后，**先别直接发给用户**——Agent 必须先在关键帧（含入场、峰值、落稳及循环动画中点）截图并亲自看图排查以下 5 项，修完再交付：

1. **防撞边与溢出**：大字末尾字母/汉字是否撞上右侧卡片、图标或超出 `1080×1920` 安全区；
2. **防空白截帧**：循环动画或入场延迟是否导致某格/某拍截出来是纯空白（课件截图必核 `--force-prefers-reduced-motion` 或落稳帧）；
3. **防字小与发糊**：手机竖屏观看尺度下字号是否过小、细字重是否发虚、遮罩/蒙层是否压糊正文；
4. **防挡主体**：放大卡片、光标或印章是否挡住人物眼睛、脸部或核心证据文字；
5. **防机位呆板与卡顿**：运动是否有预备/缓动呼吸感而非匀速硬平移，导出 MP4 编码与音轨是否可直接进 Editroom / ChatCut / 剪映。
