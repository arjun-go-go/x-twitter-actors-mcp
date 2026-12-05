# 在 AI Agent 中使用 X（Twitter）数据

通过 Apify 官方 MCP，在 Claude Code、Codex 或其他兼容客户端中使用 Arjun 的 X Actors。

本仓库提供可安装的 Skill、客户端连接说明和真实结果示例，覆盖当前公开的 24 个 X 相关 Actors。

**[在 Apify 试跑](#从一个小样例开始) · [在 Agent 中使用](docs/getting-started.md)**

[English](README.md) · [注册与授权](docs/apify-account-and-auth.zh-CN.md) · [客户端指南](docs/clients/README.md) · [FAQ 与费用](docs/faq.md) · [全部工具目录](catalog/README.md)

## 真实结果预览

以下是 **2026 年 12 月 5 日**使用 `AI researcher` 搜索得到的真实账号：

| 用户名 | 名称 | 粉丝数 | 主页 |
| --- | --- | ---: | --- |
| `berkeley_ai` | Berkeley AI Research | 304,921 | [查看 X 主页](https://x.com/berkeley_ai) |
| `SwissCognitive` | SwissCognitive, AI Venture, Advisory & Research | 143,615 | [查看 X 主页](https://x.com/SwissCognitive) |
| `AAAPadSF` | Autonomous Ai Agents PAD by PaloAlto Research Lab | 137,381 | [查看 X 主页](https://x.com/AAAPadSF) |

[查看全部 5 条 JSON](examples/find-creators/result.sample.json) · [查看 CSV](examples/find-creators/result.sample.csv) · [查看输入和运行记录](examples/find-creators/README.md)

这是采集当时的结果，包含用户名、简介、粉丝数、认证信息和主页链接等字段；实时数据可能变化。

### 真实 Agent：从需求到 CSV

[查看 Codex 实际执行示例](examples/agent-people-search/README.md)：只给出搜索目标，由 Codex 读取 Skill、选择 People Search、查看 Schema 与价格、执行一次查询、读取 Dataset，最后导出 3 条真实资料的 [CSV](examples/agent-people-search/creators.csv) 和 [JSON](examples/agent-people-search/creators.json)。示例附有实际提示词、工具调用、Run ID 和耗时。

### 从数据到交付文件

| 目标 | 已生成的真实样例 | 完整流程 |
| --- | --- | --- |
| 创作者／研究账号清单 | [5 个账号的报告](workflows/creator-research/report.md) 与 [CSV](workflows/creator-research/shortlist.csv) | [研究清单流程](workflows/creator-research/README.md) |
| 推文传播参与者报告 | [转推／引用报告](workflows/campaign-propagation/report.md) 与 [去重 CSV](workflows/campaign-propagation/participants.csv) | [传播报告流程](workflows/campaign-propagation/README.md) |

这两个流程复用现有真实数据。运行 `python workflows/build_sample_reports.py` 可重新生成样例文件，无需新增 Actor 运行。需要实时数据时，按流程中的提示词在自己的 Apify 账号下采集。

## 从一个小样例开始

| 目标 | 示例 | 在 Apify 试跑 |
| --- | --- | --- |
| 导出账号粉丝 | [OpenAI 的10条粉丝资料](examples/export-followers/README.md) | [导出 X 粉丝到 CSV](https://apify.com/arjun_code/x-twitter-followers-followings-scraper/examples/get-x-followers) |
| 按领域找账号 | [AI researcher 的5条搜索结果](examples/find-creators/README.md) | [寻找创作者和影响者](https://apify.com/arjun_code/x-twitter-people-search-scraper/examples/find-influencers-and-creators-on-x) |
| 查看推文传播参与者 | [小批量转推与引用作者](examples/collect-post-engagement/README.md) | [导出转推与引用作者](https://apify.com/arjun_code/x-twitter-retweeters-scraper/examples/export-x-retweeters-and-quote-authors-together) |
| 查看 X 提供的账号背景 | [账号地区、来源和用户名变更](examples/check-account-origin/README.md) | [查看账号来源](https://apify.com/arjun_code/x-twitter-account-origin-scraper/examples/find-x-account-origin-from-profile-url) |
| 理解授权邮箱查询的返回结果 | [演示地址的真实无匹配结果](examples/email-lookup/README.md) | [Email Lookup Actor](https://apify.com/arjun_code/x-twitter-email-lookup) |
| 导出评论作者和讨论上下文 | [原运行 20 条，展示其中 5 条](examples/collect-replies/README.md) | [收集评论用于反馈研究](https://apify.com/arjun_code/x-twitter-replies-scraper/examples/export-x-reply-thread-context) |

Task 是已经保存好参数的任务模板，打开后可在 Apify 中修改并执行。执行前查看预设输入和 Actor 价格；模板参数可能与仓库里的示例不同。也可以按下面的步骤通过 Agent 调用。

Email Lookup 链接打开 Actor 页面，开始运行时可使用示例中的演示 JSON，或换成你自己的、获得授权的输入。公开样例为真实的无匹配状态，不含个人邮箱关联数据。各示例标明采集日期，并区分本次运行与复用的历史快照。

## 使用方法

1. 先[注册或登录 Apify](https://console.apify.com/sign-up)，查看所选 Actor 的价格。远程 MCP 快速开始使用 OAuth 浏览器授权；其他接法是否需要 Token，见[注册与授权指南](docs/apify-account-and-auth.zh-CN.md)。
2. 从[客户端指南](docs/clients/README.md)选择 Codex、Claude Code、Cursor／Grok Build、VS Code／Copilot、Claude Desktop 或 ChatGPT web，按适用条件连接并授权。指南区分实际运行验证与官方文档核对。
3. 可选安装入口 Skill：

```bash
npx skills add arjun-go-go/x-twitter-actors-mcp --skill x-twitter-research
```

4. 告诉 Agent 要使用的工具、输入及结果数量，例如：

```text
使用 x-twitter-research Skill 和
arjun_code/x-twitter-followers-followings-scraper，
获取 OpenAI 当前可提供的最多10条粉丝资料，
读取该次运行的 Dataset，以表格返回用户名、简介、粉丝数、蓝标和主页链接，
并附上 Run ID。
```

## 费用与数据含义

仓库由这些 Actors 的开发者 Arjun 维护。指南和 Skill 开源；Actor 在你自己的 Apify 账号下运行，并按对应页面的当前规则收费。可能包含启动费和结果费。示例无需提供 X 登录 Cookie 或官方 X API Key。

示例是注明采集时间的真实结果片段。X 当前可返回的数据可能少于页面总计数。没有结果、部分结果和错误，应保留 Actor 返回的状态与提示。

[费用算例](docs/pricing.md)按 2026 年 12 月 5 日核对的 FREE 层级事件价格计算，并注明启动事件与结果数量假设；金额为算例，不是固定报价。[FAQ](docs/faq.md)说明 MCP 与 Skill 的区别、授权、无结果处理和 Dataset 读取方法。

账户与受众、帖子内容、互动核验、社群、Lists 和监控等完整能力见 [目录](catalog/README.md)。本版的真实 MCP 调用记录见 [示例记录](docs/example-runs.md)。

[MIT](LICENSE) 适用于本仓库内容；在线服务另有其价格与条款。本项目独立于 X Corp。
