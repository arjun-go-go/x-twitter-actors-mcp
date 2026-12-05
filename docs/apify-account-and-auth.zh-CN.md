# 注册 Apify 并完成 Agent 授权

[English](apify-account-and-auth.md) · [选择使用场景](../README.zh-CN.md#从一个小样例开始)

使用你自己的 Apify 账号运行这些 Actors。本项目的远程 MCP 快速开始采用浏览器 OAuth 登录授权，可以直接完成连接，无需手动复制 Token。

## 先选择使用方式

| 使用方式 | 需要做什么 | 是否手动复制 Token |
| --- | --- | --- |
| 在 Apify 网页上运行 | 注册并登录 | 不需要 |
| 远程 MCP＋OAuth | 在 Agent 中连接 MCP，再完成 Apify 浏览器登录授权 | 不需要 |
| Apify CLI | 执行 `apify login`，在浏览器中登录 | 不需要，CLI 会管理设备 Token |
| API、SDK、本地 stdio MCP 或 Bearer 认证客户端 | 创建 Token，并配置到对应集成 | 需要 |

## 1. 注册账号

1. 打开 [Apify 注册页面](https://console.apify.com/sign-up)，按页面提供的方式完成注册。
2. 登录 [Apify Console](https://console.apify.com/)。已有账号可以直接使用。
3. 打开准备使用的 [Actor 或示例](../README.zh-CN.md#从一个小样例开始)，查看当前价格。

本仓库的指南和 Skill 开源；Actor 运行按对应产品的规则在你自己的 Apify 账号下计费。建议从10条粉丝资料等小样例开始。

## 2. 通过 OAuth 连接远程 MCP

这是本项目 Agent 示例优先采用的方式。

1. 从[客户端指南](clients/README.md)选择 Codex、Claude Code、Cursor／Grok Build、VS Code／Copilot、Claude Desktop 或 ChatGPT web，按对应的适用条件添加连接。其他客户端可使用 [Apify 配置器](https://mcp.apify.com/)。
2. MCP 地址为：

   ```text
   https://mcp.apify.com/?tools=fetch-actor-details,call-actor
   ```

3. 客户端打开 Apify 浏览器页面后，登录自己的账号并完成页面中的授权提示。
4. 返回 Agent，确认 MCP 已连接，再运行 [小样例](../examples/export-followers/README.md)。

OAuth 会处理这条连接的授权。本流程无需把 Token 复制到项目配置文件中。已经安装并连接 Apify 官方插件的用户，可以复用其现有连接。

## 3. 集成需要 Token 时如何获取

API、SDK、本地 stdio MCP 或选择 Bearer 认证时，使用这条路径：

1. 打开 Console 的 [API 与集成设置](https://console.apify.com/settings/integrations)。
2. 在个人 API Token 区域选择新建 Token。
3. 填写容易识别的描述，例如 `x-twitter-research`，按需要设置权限范围或有效期。
4. 创建后复制页面显示的完整值，保存到密码管理器或对应集成的凭证设置中。

完整值只在创建或轮换时显示。以后找不到原值时，可以新建替代 Token，或使用轮换功能获取新值。

把 Token 配置到客户端的密钥设置，或支持该方式的软件所使用的 `APIFY_TOKEN` 环境变量。HTTP 集成可以使用：

```http
Authorization: Bearer YOUR_APIFY_TOKEN
```

`YOUR_APIFY_TOKEN` 是示例占位符。实际值只填入你自己的集成设置。各客户端配置格式不同，可以用 [Apify 配置器](https://mcp.apify.com/) 生成适合自己的 Bearer 配置。

## 可选：Apify CLI 登录

选择 CLI 工作流并安装 Apify CLI 后，执行：

```bash
apify login
```

在浏览器中完成登录，CLI 会创建并保存设备 Token。使用本项目的远程 MCP 快速开始时，无需额外安装 Apify CLI。

## 开始第一次运行

可以选择 [10条粉丝资料](../examples/export-followers/README.md)、[5条账号搜索结果](../examples/find-creators/README.md) 或[转推与引用作者](../examples/collect-post-engagement/README.md)。

网页用户把示例的 `input.json` 填入 Actor；Agent 用户连接 MCP 后复制示例提示词。完成后读取结果，并保留 Run ID。各示例都附有产品价格入口和注明采集时间的真实样本。

## 官方参考

依据2026年12月5日的官方文档整理，客户端界面可能随版本变化。

- [MCP 连接与授权](https://docs.apify.com/mcp#connect-and-authorize)
- [API Token 与认证](https://docs.apify.com/integrations/api#api-token)
- [CLI 安装与登录](https://docs.apify.com/cli/docs/installation)
