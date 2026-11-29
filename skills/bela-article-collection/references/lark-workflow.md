# 飞书归档与首页精选

从独立的文章工作目录运行命令，图片与 XML 使用相对路径。所有命令显式使用同一个用户身份。帮助可用 `lark-cli <域> +<命令> --help` 查询；首次使用富文本写入时读 `lark-cli skills read lark-doc/references/lark-doc-xml.md`。

## 选定分类与去重

```sh
lark-cli wiki +node-get --as user --node-token "$wiki_parent_url"
lark-cli wiki +node-list --as user --space-id "$space_id" --parent-node-token "$parent_node_token" --page-all
```

用解析结果中的 `space_id` 和 `node_token`，沿实际栏目逐级列出子节点；检查分页尚有余项时继续翻页。写入前确认分类节点仍属于用户选定范围。用户选了新栏目才在指定节点下建相应 Wiki 子节点。

同一请求内先合并相同文章来源；只去除已知跟踪参数及已确认的同一篇文章内的段落锚点。保留微信文章身份参数、会改变正文的查询参数及前端路由，例如博客的 `/#/post/a` 和 `/#/post/b` 是两个页面。不能确定时分别读取核对。此规范化只用于查重，正文引用链接保留原有参数与锚点。X 按已核实的文章或 status ID 处理，只有上游确认是同一文章时才合并不同 ID。在目标范围内用已知归档链接、目录和标题定位候选，以 `docs +fetch` 核实题头原链或等价来源 ID。标题相同并不足以去重。已收录时复用原页面；如需更新，先明确是哪一篇和哪些段落。

## 创建与核验

```sh
lark-cli docs +create --as user --parent-token "$category_node_token" --doc-format xml --content @./article.xml
lark-cli wiki +node-list --as user --space-id "$space_id" --parent-node-token "$category_node_token" --page-all
lark-cli docs +fetch --as user --doc "$archived_url" --doc-format xml --detail with-ids
```

1. 文档内按正文顺序嵌入本地 `<img path="@./imgs/name.png"/>`。采集器只保留远程图而未下载时，先经同一采集器补齐并核验。简单地粘贴图片 URL、把一批图追加到文末都会破坏图文对应。
2. 读取创建响应的 `data.document.document_id`、URL 和 `warnings`。在实际分类节点的子项中，匹配该文档的 `obj_token` 取 `node_token`；用已核实的目标租户域名和 Wiki 节点生成读者链接。回读 XML 核对原链、末段、图片 token、数量、图注、相邻正文。超长文章按章节或范围读取到末段。
3. 创建超时或返回了警告时，按父节点、来源链接和正文检查已有页，再决定是否需要创建或只修补原页。缺图时修复原位置、再次回读。保存的工作稿和已拿到的文档链接可供重试；如部分完成，就按事实返回已归档、待补图或待回读。重复运行不得增加同一篇文章或同一条首页推荐。

## 编辑首页

1. 只编辑用户指定的首页。已有归档页面可直接进入此流程，先核实目标页和待推荐文章。以 `docs +fetch --detail with-ids` 找到更新栏目、推荐当天的日期标题、已有文章链接及相邻块。首页采用的日期来自推荐日，篇首日期来自原文。首次绑定时首页没有明确的更新区域，先让使用者指定插入位置。
2. 在当天栏目内插入「已归档文章的可点击标题 + 中文导读」。导读用一句话说清作者解决的问题，确需提示适合谁读时再加一句。例如「作者用一次部署失败示范如何从日志定位超时，适合第一次排查线上问题的开发者。」题名另计；把导读中的问句、感叹句也逐句计入，超过两句就合并或删去开场问句。若选用原封面或用户提供的卡图，紧接该条插入；无合适图片可只放文字。当天尚无日期标题时，按页面已有层级与排序添加。同日同篇已有条目就复用。保留历史日期和页面其他内容。
3. 重新读取目标区段的最新块 ID，再用最小范围插入。例如以更新栏目标题或该日期下最后一条的末块为锚点：

```sh
lark-cli docs +update --as user --doc "$homepage_url" --command block_insert_after --block-id "$anchor_id" --doc-format xml --content @./selection.xml
lark-cli docs +fetch --as user --doc "$homepage_url" --detail with-ids
```

检查日期、目标 Wiki 链接、导读、可选图片以及该文章出现的次数。若写入超时，先回读再重试。首页失败时保留已核实的文章链接，只重试首页部分。
