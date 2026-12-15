# 维护 Bela Skills

这是面向公开使用的 Agent Skill 合集，默认中文介绍（配套 `README.en.md`）。

## 目录与标准格式

- 对外分发的 Skill 统一放在 `skills/<name>/SKILL.md`，目录名与 YAML `name` 完全一致，统一使用 `bela-` 前缀和小写连字符。
- 每个 Skill 目录严格遵循 Agent Skills 规范，**只保留运行时必需文件**：
  ```text
  skills/<name>/
  ├── SKILL.md        # 必需（包含 name、description 与 metadata.version）
  ├── scripts/        # 可选（仅放运行时可执行脚本）
  ├── references/     # 可选（AI 按需加载的参考文档）
  └── assets/         # 可选（运行时模板与必需素材，使用英文文件名并控制图片体积）
  ```
- **不要在 Skill 目录内放置**：`README.md`、`INSTALL.md`、`TESTING.md`、`docs/`、`tests/`、`agents/openai.yaml`、`.DS_Store` 或重复的 `LICENSE`（根目录已提供统一 `LICENSE`，仅上游第三方衍生包按需保留独立署名许可）。
- 仓库展示预览图与迁移记录统一放入根目录 `docs/`；自动化单测统一放入根目录 `tests/`。
- 根目录不添加 `SKILL.md`，避免合集被识别成单个 Skill；本地维护用第三方 Skill（`.agents/`、`.claude/`、`skills-lock.json`）保持在 `.gitignore` 中，不提交到公开仓。

## 用户配置

需要记住跨任务偏好的 Bela Skill 使用当前用户主目录下的 `~/.bela-skills-config/`。每个 Skill 只管理自己的 `<skill-name>.config`（UTF-8 JSON），随包只在 `assets/` 中分发配置样例。账号令牌、密码和一次性授权交由相应工具管理。

## 目录同步

新增、改名、移动、删除 Skill 或调整分类时，同步更新：

1. `README.md` 与 `README.en.md`：中英文用途、分类、安装示例与相对链接。
2. `skills.json`：机器目录中的名称、路径、说明与分类。
3. `skills.sh.json`：网站分组中的名称与归属。
4. `docs/MIGRATION.md` 与 Skill 内部引用。

## 改动与回测验收

每次新增或修改 Skill 后，提交前必须完成回测：

1. **格式与链接校验**：检查所有 `SKILL.md` 的 YAML frontmatter 合法、名称与目录一致、无非标准外显文件、所有 Markdown 内部相对链接有效。
2. **功能与单测回测**：运行 `tests/` 下全部自动化单测，以及改动涉及的运行时脚本实测（验证真实输入/输出，避免外强中干）。
3. **CLI 发现与隔离安装实测**：运行 `npx skills add . --list` 核对发现结果，并在临时目录实际执行单项与多项安装，确认安装后文件树干净完整且不污染用户全局目录。
4. 区分「可发现」「已安装」「功能已验证」，向用户如实报告验证范围与未覆盖项。
