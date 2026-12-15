# 迁移清单

## 2026-12-14 目录与格式标准化

按 Agent Skills 通用规范完成仓库与 Skill 目录瘦身：

- 仓库根目录移除本地维护用第三方工具（`.agents/`、`.claude/`、`skills-lock.json`）及过期内部笔记（`MEMORY.md`、`CLAUDE.md`），统一在根目录添加 `LICENSE`，将本迁移清单与 README 预览图收拢至 `docs/`，开发单测收拢至 `tests/`。
- `skills/<name>/` 下 10 个 Skill 严格收敛为 `SKILL.md` + 可选 `scripts/`、`references/`、`assets/`（仅上游衍生 `bela-draw-your-font` 保留独立 MIT 署名），移除非标准 `agents/openai.yaml` 与多余展示文档/测试。

## 2026-12-12 合集精简

当前合集提供 [10 个 Skill](../README.md#按需求找-skill)，从主分支移除了 15 个目录。更新旧工作流时，先对照 [`skills.json`](../skills.json) 核对名称和路径。小红书与视频号剪辑统一使用 [`bela-video-editing`](../skills/bela-video-editing/SKILL.md)，章节进度条使用 [`bela-jindutiao`](../skills/bela-jindutiao/SKILL.md)。

```bash
npx skills add belalee-ai/bela-skills --list
npx skills add belalee-ai/bela-skills --skill bela-video-editing --skill bela-jindutiao
```

仓库下架不会自动卸载已安装的副本。需要取回旧文件时，见[历史版本](#历史版本)。

## 视频号下载与拆解改名

`bela-wechat-video-download-copy-to-lark` 已改名为 [`bela-wechat-channel-video-download-and-analysis`](../skills/bela-wechat-channel-video-download-and-analysis/SKILL.md)。更新按名称调用的命令、工作流和本机 Skill 引用。项目级安装命令如下：

```bash
npx skills add belalee-ai/bela-skills --skill bela-wechat-channel-video-download-and-analysis
```

首次使用时选择本地、飞书或两处，之后可复用保存偏好。本地默认在 `~/视频号爆款拆解/` 按视频建目录，交付视频、口播稿和带图 Markdown 拆解报告。选择飞书或两处时，作品目录建在用户给出的飞书文件夹或知识库父节点下。保存偏好记录在 `~/.bela-skills-config/bela-wechat-channel-video-download-and-analysis.config`。下载器与环境配置详见 [配置说明](../skills/bela-wechat-channel-video-download-and-analysis/references/setup-and-updates.md)。

## 2026-11-15 统一合集目录

Skill 从仓库根目录迁入 `skills/<name>/`。引用旧文件直链时，在路径前增加 `skills/`，例如将 `bela-broll/SKILL.md` 更新为 [`skills/bela-broll/SKILL.md`](../skills/bela-broll/SKILL.md)。按名称安装的命令不受目录迁移影响。

## 旧仓库来源

| 旧仓库或本地名称 | 合集入口 |
| --- | --- |
| [bela-video-editing-workflow-bundle](https://github.com/belalee-ai/bela-video-editing-workflow-bundle) | [个人剪辑](../skills/bela-video-editing/SKILL.md)、[章节进度条](../skills/bela-jindutiao/SKILL.md)、[B-roll](../skills/bela-broll/SKILL.md)、[贝拉小人物](../skills/bela-ip-pic/SKILL.md)、[手绘漫画](../skills/bela-hand-comic/SKILL.md)、[视频帧艺术化](../skills/bela-videoframe-art/SKILL.md) |
| [bela-hand-comic](https://github.com/belalee-ai/bela-hand-comic) | [`bela-hand-comic`](../skills/bela-hand-comic/SKILL.md) |
| [bela-videoframe-art](https://github.com/belalee-ai/bela-videoframe-art) | [`bela-videoframe-art`](../skills/bela-videoframe-art/SKILL.md) |
| `lidali-ai-content-editing` | [`bela-video-editing`](../skills/bela-video-editing/SKILL.md) |
| `belalee-broll` | [`bela-broll`](../skills/bela-broll/SKILL.md)，已合并人物与风格参考及制作流程 |
| `ameng-tiny-png` | [`bela-tiny-png`](../skills/bela-tiny-png/SKILL.md) |
| [draw-your-font](https://github.com/danilo-znamerovszkij/draw-your-font) | [`bela-draw-your-font`](../skills/bela-draw-your-font/SKILL.md)，继续使用上游 npm 包并随附 [MIT 许可](../skills/bela-draw-your-font/LICENSE) |

## 历史版本

- [2026-12-12 精简前的完整目录](https://github.com/belalee-ai/bela-skills/tree/03c98eb9f1805be57168e828c8c1005f5bb9581d/skills)（`03c98eb`）
- [此前的迁移记录和 2026-11-18 下架清单](https://github.com/belalee-ai/bela-skills/blob/03c98eb9f1805be57168e828c8c1005f5bb9581d/MIGRATION.md#历史版本)
