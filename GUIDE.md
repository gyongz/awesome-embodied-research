# 运行与维护

## 本地运行

需要 Python 3.10 或更新版本，仅使用标准库。在仓库根目录运行：

```bash
python3 radar.py
python3 radar.py --days 7
python3 radar.py --render-only
python3 -m unittest discover -s tests
```

采集默认回看近 14 个自然日，按北京时间计算截止日期。结果按 arXiv 编号或 DOI 增量合并，arXiv 重新投稿的版本共享同一条目。OpenAlex 若没有关联 arXiv 编号，会议版与预印本可能并列。详细状态保存在 `data/catalog.json`，来源故障时保留已有结果。可用 --days 扩大回溯范围。达到请求上限时，已取得的数据仍会写入目录。

## GitHub 自动更新

把此目录作为 GitHub 仓库根目录使用，并让默认分支包含 `.github/workflows/update.yml`。工作流计划每天北京时间 **08:27** 更新，也可在 Actions 中手动运行「更新具身研究雷达」。允许工作流向默认分支写入后，它会提交更新后的首页、目录和 JSON。受分支保护的仓库需按团队规则配置写入方式。GitHub 可能延迟调度。 [GitHub 定时工作流](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

通常可以直接使用公开接口。可选的 `OPENALEX_API_KEY` 配置为仓库 Actions Secret 或同名本地环境变量，用于取得独立额度和分页。无密钥时每轮查询一页，使用 IP 共享额度；达到上限会记录状态。 [OpenAlex API](https://help.openalex.org/api/)

## 采集规则

- arXiv 检索具身相关的首次提交。论文方向由标题和摘要做关键词初筛，是阅读索引。 [arXiv API](https://info.arxiv.org/help/api/user-manual.html)
- 产业论文要求可回溯的论文作者机构信息、OpenAlex 机构记录或团队发布页。机器人型号、模型名称和摘要中提到的公司不会用于确定署名。关注名单中各团队的自动覆盖取决于公开来源和机构元数据。
- 官方动态自动读取 Google DeepMind、NVIDIA 和 Figure 的公开订阅或新闻索引。带时区的订阅时间按北京时间展示，另有人工核实的技术报告及开源发布。 [Google DeepMind](https://deepmind.google/blog/) · [NVIDIA Robotics](https://developer.nvidia.com/blog/category/robotics/) · [Figure](https://www.figure.ai/news)
- 论文中的网页、代码和数据链接是原文给出的线索。代码是否已公开、评测设置及可复现性请以原项目为准。

## 编辑目录

在 [sources.json](sources.json) 修改跟踪机构、方向词表和资源链接。在 [data/curated.json](data/curated.json) 用不带版本号的 arXiv 编号补充机构证据、项目链接、排除条目，或增加经核实的官方发布。修改后运行 `python3 radar.py --render-only` 生成首页和目录。新增一篇历史 arXiv 论文时联网运行一次，让采集器按编号取回论文元数据。
