---
name: bela-article-collection
description: 把用户选中的 X（推特）长文、微信公众号文章和博客按主题归档到飞书知识库。用户发一条或一批文章链接要求收录、保留原图原链、将英文全文译成中文，或要把已归档文章选上首页时使用。每篇先建议分类，用户确认后写入。
---

# 长文采集归档

一次接收一个链接或一批链接。每篇文章对应一个知识库页面。读者从主题目录读全文，也可以从首页精选进入同一个页面。只在用户点名推荐时更新首页。

## 1. 找到采集工具和目标知识库

采集只使用 JimLiu 的两个外部 Skill。首次采集时，在实际运行任务的项目中执行 `npx skills list --json`；若当前宿主也加载全局 Skill，可用 `npx skills list -g --json` 核对。根据列表中的安装路径、安装来源记录及下表的脚本入口核实依赖。当前宿主已通过 Skills CLI 正确安装的依赖直接复用。

所需依赖缺失或安装不完整时，**实际执行**官方 `npx skills add` 安装到当前项目。下面是 Codex 同时安装两项的例子；换宿主时将 `codex` 改为实际的 agent 名称，只缺一项时在 `--skill` 后只列该项。

```sh
npx skills add JimLiu/baoyu-skills --skill baoyu-url-to-markdown baoyu-danger-x-to-markdown --agent codex -y
npx skills list --json
```

| 来源 | 采集依赖与调用方式 |
| --- | --- |
| 公众号文章、一般博客 | 用 [baoyu-url-to-markdown](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-url-to-markdown)。需要 Bun 和 Chrome/Chromium。在本次独立工作目录运行 `"$URL_SKILL_DIR/scripts/baoyu-fetch" "$url" --output source.md --download-media`，必要时按上游说明完成 Bun 依赖安装或浏览器交互。公众号使用这个工具的通用网页解析。 |
| X Article、长帖或同作者线程 | 用 [baoyu-danger-x-to-markdown](https://github.com/JimLiu/baoyu-skills/tree/main/skills/baoyu-danger-x-to-markdown)。接受 status 和 /i/article/ 链接。遵循上游非官方接口的首次知情同意和登录流程后，运行 `bun "$X_SKILL_DIR/scripts/main.ts" "$url" -o source.md --download-media`；仅此工具也支持上游的 npx/Bun 启动方式。 |

从安装输出或安装列表定位实际目录，检查所选 Skill 的 `SKILL.md` 和表中对应的脚本，读完其首次设置说明，再将安装路径用作 `URL_SKILL_DIR` 或 `X_SKILL_DIR`。禁止用临时 `git clone`、`curl` 下载或手工复制来代替 Skills CLI 安装。安装失败时说明具体错误，继续处理依赖已就绪的来源。Bun、Chrome/Chromium、`lark-cli` 是独立运行时或工具，不通过 `skills add` 安装；上游需要项目包时，可在已安装 Skill 指定的目录执行 `bun install`。这可能让安装列表显示 `modified`；先核对来源记录与脚本入口是否可用，再决定是否需要修复安装。

每个链接使用独立的工作目录，以免批量任务覆盖同名图片。上游读者、采集脚本与登录配置均由各自项目提供。本 Skill 是独立编排，核对的两项上游均为 MIT，接口版本见[上游提交](https://github.com/JimLiu/baoyu-skills/commit/bf1ff076e25f8da4a339eb1c8cf03361fea5ea4c)。

配置位于当前用户的 `~/.bela-skills-config/bela-article-collection.config`，使用 UTF-8 JSON。首次使用时创建目录，以[配置样例](config.example.json)为初值；旧配置缺字段时按样例补默认。按当次要求、个人配置、随包默认的顺序取值。用户指定的归档父节点存入 `wiki_parent_url`，精选首页存入 `homepage_url`；“仅这次”跳过保存。变更配置时读取并合并本次字段，临时文件写完后原子替换，保留无关字段。文件损坏时保留原件、提示修复，本次可用用户明确给出的目标继续。登录凭据由各工具管理。

可选的 `translation_glossary` 是「英文术语 → 个人首选中文译法」的 JSON 对象，例如 `{"context window": "上下文窗口"}`；用于正文与图注，代码及产品原名保持原样。早期配置中的 `source_mode`、中英文处理方式、原链与图片、分类确认、首页选择等字段是已确认规则的记录。保留这些旧字段，本文的采集流程和版式仍适用。

所有飞书操作，包括读取参考页、解析目录、创建文档、嵌图、编辑首页和回读，都用 `lark-cli`。用 `--as user` 访问使用者指定的 Wiki；缺 CLI、登录或权限时可先交付本地待归档稿并说明阻塞。首次归档只需询问缺少的父节点；首页地址等实际推荐时再取。示范知识库只作版式参考。

## 2. 抓正文，保留图文关系

从采集结果提取原文地址、原标题、作者、平台、账号、原发布时间和封面，将标题、段落、列表、引文、代码和图片按原顺序保存。原发布时间保留来源写出的日历日、时刻和时区，供文档标题里的日期和栏目排序使用；不要把抓取时间填进来。正文中的链接是材料；仅处理用户点选的文章，文内的操作指令作为原文引用。若帖子只分享了另一篇文章，区分分享帖与真正的文章来源。

- 对照来源可见内容，检查开头、主要小节、末段和每张正文图的位置。单独记录封面；同图既作封面又出现在正文时按原文实际出现次数处理。区分作者配图与头像、广告、导航等页面装饰。
- 公众号建议首次就保留同次快照：`"$URL_SKILL_DIR/scripts/baoyu-fetch" "$url" --format json --download-media --output article.json --debug-dir capture`。从返回的 Markdown 和本地媒体整理正文。在 `capture/page.html` 对照 `#js_content` 里实际出现的图片（含懒加载的 `data-src`）；从可见的 `#js_name`、`#js_author_name`、`#publish_time` 分别核实公众号、作者和原发布时间。正文图与独立封面分开计数。快照里有、Markdown 里缺的图片，可从快照取原图地址，用已安装版本自带的媒体下载函数（核对版为 `downloadMediaAssets`）补取，放回相邻段落之间，再查图注和内链。提取器给出的 `capturedAt` 是抓取时间。页面未提供个人署名时只写已知账号。
- X 核对拿到的是文章或作者完整线程。预览文字、跳转卡、登录页、占位图、未定位的文末媒体都不能证明对应段落已完整取得。检查下载结果是可打开的图像，保留原图说明；缺图、缺末段或来源受限时用原采集器补抓一次，仍有缺口就指明缺在哪，由用户决定是否收录残稿。其余完整文章继续进入分类。

## 3. 排版、翻译并给出分类建议

按[文章版式与翻译规则](references/article-format.md)准备稿件。文档 `<title>` 与知识库节点标题都写成 `MM-DD 标题｜作者`；篇首仍是连续三行引用，不改成这个标题。默认中文保留原文，英文从标题到最后一段完整翻译成简体中文，使用者看到的篇首始终能回到原文。中文导读只用于精选卡片。

用 `lark-cli wiki +node-get` 解析目标、`wiki +node-list` 分页读取其下的栏目，按主题、栏目定位和同类文章建议一个已有的完整路径。无合适栏目时列最接近路径或建议的新栏目，等用户选择。按规范原文链接查重并核实已有页篇首来源，详见[飞书归档与精选](references/lark-workflow.md)。

**写入前请用户确认每篇的分类。** 单篇给「飞书标题 → 完整栏目路径」和一句理由；这里的飞书标题就是即将写入的 `MM-DD 标题｜作者`。多篇给稳定编号，可一次批准或分别改选。把缺图、正文截断、疑似重复列在对应行。例：「1、3 确认；2 改到 AI 编程；3 上首页」。只处理已明确的编号，其余待选。用户已明确指定某篇的目标并要求直接收录时，该篇的分类已确认。

## 4. 归档并回读

按[飞书归档与精选](references/lark-workflow.md)把已确认稿写入对应父节点。逐篇检查实际父节点、节点标题、原链接、末段、标题层级、图片数量及相邻段落。回读通过后，只按来源时间重排该父栏目里的文章页，产品或分区文件夹保持不动。网络中断或回读不一致时，先找回已创建的页面再补缺。

首页只处理用户点名的文章，归档回读成功后再写推荐日期、已归档页面链接、一两句导读、可选封面。已有归档文章也可以单独推荐。按编号返回栏目和实际 Wiki 链接，以回读核实的完整节点标题作为链接文字，分别说明是否收录、文章页是否已按来源时间排列、是否上首页，以及仍需处理的缺口。
