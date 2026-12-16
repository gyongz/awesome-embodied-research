# 运行与维护

## 本地运行

使用 Python 3.10 或更新版本，基础采集只依赖标准库。进入仓库根目录后，按需运行以下命令。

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

## 论文检索与日报

进入[检索网站](https://gyongz.github.io/awesome-embodied-research/)可搜索中文机构名、标题、作者、论文编号、中英文摘句，空格分开的多个关键词需同时匹配。方向、团队、日期与资源筛选可以组合使用。研究方向下拉框还可按综述、技术报告、数据集、基准评测筛选，类型由标题和摘要线索识别。部分偏自动驾驶的历史论文单独标记为相邻方向。网址保留当前筛选条件，收藏仅存在当前浏览器。资源类型按原始链接判断，不能证明权重、数据或代码仍可下载。

[每日新增](DAILY.md) 展示最近采集日的新增论文、重点机构解读与新收录的官方动态。在网页「每日新增」中可以切换历史收录日。首次收录日期按北京时间记入 `first_seen`，历史数据根据历次 Git 提交里的目录日期还原。当天重复运行时保留早先收录的条目，补采论文计入实际收录日。新建人工动态时也请注明 `first_seen`。页面中的发表日期、公告日期和仓库创建日期保持来源原值。

## 中文摘译与本地建站

采集、渲染及建站只用 Python 标准库。若要为新论文生成中文摘译，在 Python 3.12 虚拟环境中运行以下命令。

```bash
python -m pip install -r requirements-reading.txt
python radar.py
python readings.py
python radar.py --render-only
python build_site.py
python -m http.server 8000 --bind 127.0.0.1 --directory _site
```

- 从原始摘要选取研究问题、作者提出的方法或细节，优先选用明确介绍贡献的句子。机器摘译采用 [OPUS-MT 英中模型](https://huggingface.co/Helsinki-NLP/opus-mt-en-zh) 的 [CTranslate2 转换版](https://huggingface.co/gaudi/opus-mt-en-zh-ctranslate2)。首次下载约 160 MB，固定版本并核对 SHA-256，之后在本机或 Actions 运行器推理，无需外部翻译 API 密钥。可用 `RADAR_MODEL` 指定缓存目录。
- 每轮默认最多处理 160 篇未翻译论文，可通过 `--limit` 调整。同版本复用已有译文，新版本重新提取。校订时在对应论文的 `reading` 内维护原句 `original`、中文 `zh` 和 `edited: true`。若无法取得摘要或翻译失败，保留论文入口和可用原句。机器摘译可能误译技术名词、否定词或数值，创新点来自作者陈述，需以论文原文为准。
- GitHub Pages 选择 GitHub Actions 作为发布来源。更新工作流完成采集后生成并提交日报和目录，再发布 `_site` 中的五个静态文件。翻译失败不阻塞目录发布。若上午有未翻译的英文摘句，下午会再检查一次。可手动运行更新工作流发布网页修改。

## 数据集、评测基准与分榜

[项目目录](RESOURCES.md) 和网页共用 [data/resources.json](data/resources.json)。精选项目的说明、入口和别名由维护者整理。采集时按标题与英文摘要中的项目名匹配关联论文，标记存入 `mentions`。对于历史记录，离线重建会额外匹配标题和已有英文摘句。名称可能碰巧相同，论文提及项目也不意味着提交了评测成绩。新论文随日常采集进入检索库，资源页也可以按论文类型查看近期工作。

[完整分榜](LEADERBOARDS.md) 和 [网站排行榜](https://gyongz.github.io/awesome-embodied-research/?tab=boards) 从 [data/boards.json](data/boards.json) 生成。每轮联网采集会同时刷新以下来源。

| 来源 | 评测范围 | 默认排序 |
| --- | --- | --- |
| [RoboTwin 2.0](https://robotwin-platform.github.io/leaderboard.html) | 联合训练和单任务微调分别展示，保留深度输入、提交方自报和特殊条件 | 标准与随机环境两项成功率的算术平均 |
| [RoboCasa365](https://robocasa.ai/leaderboard.html) | 多任务学习，列出原子任务、已见组合、未见组合 | 官方 Overall |
| [RoboDojo](https://robodojo-benchmark.com/leaderboard) | 仿真完整评测、真机分开展示。仿真侧仅纳入包含 Open 的结果 | 官方 Score，另列成功率 |

本站按所选指标降序计算分榜名次，同分并列，后续名次跳过相应位置。搜索仅隐藏不匹配的行，保留原名次。分数条按 0 到 100 展示。请以官方最新协议、发布条件和原始记录为准。来源更新日由榜单给出，最近核对日代表程序成功读取并校验的北京时间日期。

若榜单不可用、关键字段缺失、分数越界、更新时间回退或行数骤减超过 20%，程序保留该来源上次成功的快照并给出警告。出现协议变更时需先核对 [benchmarks.py](benchmarks.py) 的解析和筛选规则。

## 更新仓库介绍页

首页、日报、论文归档、资源目录和排行榜由 `python3 radar.py --render-only` 生成。介绍文字与布局在 [radar.py](radar.py) 的 `render` 函数维护。横幅和界面截图位于 [assets](assets/)，随仓库发布。截图展示操作方式，动态表格和网站提供最新数据。网页改版后可在本地构建并重新截取示例图。
