# 剪辑与动效工具调用速查

只按当前画面任务选**一条最短路线**，不把多个工具硬串在一条视频里。

## 1. 核心路线选型

| 当前任务 | 首选工具 / Skill | 说明 |
|---|---|---|
| 视频号极简直出（默认） | 账号 `_studio/`（`bela-prep.py` + `chassis/`）+ `FFmpeg` 主干硬切 | 80% 真实画面直拼，省去重复写壳；3–5 个高光镜头再单独做零件 |
| 提取毫秒词轴与口播气口 | `scripts/word_timeline.py`（或 `_studio/bela-prep.py timeline`） | 切镜、花字、重音卡关键词 `word.start` |
| 需要用户亲自微调时间轴/配乐 | `editroom` MCP 或 `chatcut_desktop` MCP | 仅在用户希望手动拖动气口与配乐时交付可编辑工程 |
| 3–5 个精品高光动效零件 / 网页盘点 | `HyperFrames` / `Remotion` / `GSAP` + `bela-motion-director` | 优先 2D Canvas/SVG 模拟质感防爆内存；真实操作用录屏不用假 UI |
| 概念隐喻 / 手绘补位 / 缺实拍画面 | `bela-broll` / `bela-hand-comic` / 外部生图生视频提示词 | 优先真实素材，缺位再做精绘或外部生成，不用低配库存或粗糙 SVG 凑数 |
| 录前口播稿与对标拆解 | `bela-spoken-script` / `bela-channels-remake` | 顶部必附提词器直读「纯口播稿」 |
| 仅给单人底片加特效字幕 / 包装 | `embedded-captions` / `talking-head-recut` | 不改动原有口播剪辑时按需使用 |
| 一镜到底连续形变 | `onetake`（见 [onetake-workflow.md](onetake-workflow.md)） | 仅在用户明确指定连续形变时启用 |
| 封面制作 | `bela-wechat-cover`（视频号）/ `bela-ai-xhs-cover-director`（小红书） | 独立交接，不混平台风格 |

## 2. 边界提醒

- **先真实素材，后代码动效**：能用真实录屏、官方视频、微距实拍说清的画面，不强行切到 HTML/CSS 动效框架做 UI 卡片。
- **不把归档工具当默认**：`bela-channels-recut` 已归档；仅当明确需要复查旧 1124 参数时回看，新片统一走 `bela-video-editing`。
- **局部修改不重做全局**：只改受影响区间与同步层，保留已确认口播与稳定轨道；未授权不提前渲染整片。
