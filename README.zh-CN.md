# 在 AI Agent 中使用 X（Twitter）数据

通过 Apify 官方 MCP，在 Claude Code、Codex 或其他兼容客户端中使用 Arjun 的 X Actors。

本仓库提供可安装的 Skill、客户端连接说明和真实结果示例，覆盖当前公开的 24 个 X 相关 Actors。

**[English](README.md) · [注册与授权](docs/apify-account-and-auth.zh-CN.md) · [全部工具目录](catalog/README.md) · [连接步骤](docs/getting-started.md)**

## 从一个小样例开始

| 目标 | 示例 | Apify 工具 |
| --- | --- | --- |
| 导出账号粉丝 | [OpenAI 的10条粉丝资料](examples/export-followers/README.md) | [Followers / Following](https://apify.com/arjun_code/x-twitter-followers-followings-scraper) |
| 按领域找账号 | [AI researcher 的5条搜索结果](examples/find-creators/README.md) | [People Search](https://apify.com/arjun_code/x-twitter-people-search-scraper) |
| 查看推文传播参与者 | [小批量转推与引用作者](examples/collect-post-engagement/README.md) | [Retweeters / Quotes](https://apify.com/arjun_code/x-twitter-retweeters-scraper) |

## 使用方法

1. 先[注册或登录 Apify](https://console.apify.com/sign-up)，查看所选 Actor 的价格。远程 MCP 快速开始使用 OAuth 浏览器授权；其他接法是否需要 Token，见[注册与授权指南](docs/apify-account-and-auth.zh-CN.md)。
2. 按 [Claude Code](docs/clients/claude-code.md) 或 [Codex](docs/clients/codex.md) 指南连接 Apify，并完成授权。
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

账户与受众、帖子内容、互动核验、社群、Lists 和监控等完整能力见 [目录](catalog/README.md)。本版的真实 MCP 调用记录见 [示例记录](docs/example-runs.md)。

[MIT](LICENSE) 适用于本仓库内容；在线服务另有其价格与条款。本项目独立于 X Corp。
