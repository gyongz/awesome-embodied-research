# 运行与维护

## 本地运行

使用 Python 3.10 或更新版本，仅依赖标准库。进入仓库根目录后，按需运行以下命令。

```bash
python3 radar.py                    # 采集近 14 天的论文，更新目录
python3 radar.py --days 30          # 指定回溯天数，范围为 1 至 180
python3 radar.py --render-only      # 离线重建首页和完整目录
python3 -m unittest discover -s tests
```

按 arXiv 编号或 DOI 增量合并，预印本的不同版本共享同一条目。若 OpenAlex 缺少关联编号，会议版与预印本仍可能并列。目录的截止日按北京时间计算，论文日期沿用来源给出的日期。

## GitHub 自动更新和故障处理

[更新具身研究雷达](https://github.com/gyongz/awesome-embodied-research/actions/workflows/update.yml) 在默认分支运行，需允许工作流写入仓库。计划时间为北京时间每天 **08:27**，另在 **15:43** 检查是否需要补采。当天 arXiv 已成功、没有待补窗口且各来源均成功时，下午跳过采集。也可在 Actions 中手动运行，手动触发始终采集。[GitHub 定时任务可能延迟](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)。

- 对超时、短时限流及常见服务端错误退避重试。arXiv 分页中断后先处理其他来源，再试一次。结果过多时按日期拆分查询。
- arXiv 仍未完成时，保留历史和已取得的结果，将最早待补日期写入 [data/catalog.json](data/catalog.json) 的 `arxiv_pending_from`。脚本以状态码 2 退出，工作流先提交结果，再报告失败。下轮从待补日期与常规窗口中更早的日期开始，成功后清除标记并更新 `arxiv_last_success`。
- OpenAlex、官方动态或署名页等补充来源异常时，首页和 Actions 摘要会显示状态，日志会产生警告。查看 `sources` 可区分失败、部分完成和成功但零匹配。
- [OpenAlex](https://help.openalex.org/api/) 未配密钥时每轮最多一页，可能受共享额度限制。遇到当日额度耗尽会停止该来源的当轮请求。可在仓库 Actions Secrets 或本地环境变量中设置 `OPENALEX_API_KEY`，每轮最多查询五页。请勿将密钥写入仓库。

## 论文与机构证据

- [arXiv API](https://info.arxiv.org/help/api/user-manual.html) 按首次提交日期检索，结合标题、摘要和分类初筛方向。论文提到的机器人或模型名称不用于推定机构。
- 优先使用作者机构字段、OpenAlex 机构记录和人工核实的证据。每轮最多核对 20 个配置范围内的官方项目页或组织仓库 README。仅当页面回链指向该篇论文且没有其他 arXiv 编号时，才自动加入团队线索。项目关联仍需结合原文判断具体作者关系。
- 每轮最多检查 16 篇尚无机构线索的论文，优先覆盖近期重点方向，并为较早论文预留四分之一。只读取 arXiv HTML 署名区，按版本记录检查进度。无 HTML 版本的论文可能漏标，暂不解析 PDF。

## 官方动态

[sources.json](sources.json) 配置了 16 个自动入口，覆盖 11 个团队或平台。按链接去重，保留历史动态。

- 博客与新闻包括 Google DeepMind、NVIDIA、Figure 和 Hugging Face。
- GitHub 组织包括小米、宇树、智元、地平线、银河通用、自变量、Physical Intelligence 和 NVIDIA。筛选研究相关的公开原创仓库，排除分叉、归档仓库等。
- Hugging Face 模型来自小米、宇树、地平线和智元的指定账号。
- GitHub 和 Hugging Face 各账号读取最新 100 个仓库，筛选近 120 天内创建的条目。创建日期按北京时间展示，正式发布日期以原始公告为准。

## 编辑目录

修改 [sources.json](sources.json) 中的团队别名、机构编号、官方域名、账号和方向词表。在 [data/curated.json](data/curated.json) 用无版本号的 arXiv 编号补充证据、修正链接、排除条目或添加人工核实的动态。修改后运行 `python3 radar.py --render-only`。新增历史论文时需联网运行一次以取回元数据。
