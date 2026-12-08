# 项目长期决策

只保存用户明确要求或确认的项目决策；后续更新也需有用户要求或确认。这里不自动记录任务进展、聊天流水、个人隐私、凭据或本机配置。

## 2026-11-15：合集整理

用户确认本轮采用以下范围：

- 借鉴 `jimliu/baoyu-skills` 的清晰组织方式，将现有 26 个 Skill 统一放入 `skills/<name>/`。
- 保留全部既有名称、功能与资源；本轮不合并或下架 Skill。
- 面向公开使用，README 使用中文，继续保留现有八类分类与多领域内容。
- 以 `npx skills add belalee-ai/bela-skills` 提供选择与批量安装，以 `--skill` 支持单项安装。
- 保留 `skills.json` 机器目录，增加 `skills.sh.json` 网站分组，并与 README 保持一致。
- 不新增插件市场、根 npm 包或复杂流水线。
- `AGENTS.md` 保存共同维护规范；`CLAUDE.md` 引入共同规范；本文件保存长期决策。
- 本轮授权整理、验证并同步 GitHub。此授权只描述本次任务，不代表未来所有发布均已获授权。

## 已知遗留

以下是本轮确认保留并显式记录的现状，不视为已经修复：

- `bela-channels-remake` 仍含 Lidali 本人专用表述。`bela-channels-recut` 已归档；现行视频号路径是 `bela-video-editing`。后续通用化需另行确定范围。
- `bela-ip-pic` 围绕作者的 Bela 角色与参考资源工作，不能把作者身份默认套用于其他用户。
- 各 Skill 所需的 ChatCut、Hypit、飞书、图片生成等外部能力并不由合集安装一并提供；安装验证与功能验证分别报告。
