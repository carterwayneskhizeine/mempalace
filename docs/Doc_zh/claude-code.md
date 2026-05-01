# Claude Code 插件

使用 Claude Code 运行 MemPalace 的推荐方式 — 通过原生市场安装。

## 安装

```bash
claude plugin marketplace add MemPalace/mempalace
claude plugin install --scope user mempalace
```

重启 Claude Code，然后输入 /skills 验证 "mempalace" 出现在列表中。

## 工作原理

安装插件后，Claude Code 会自动：

- 启动时启动 MemPalace MCP 服务器
- 获得所有 29 个工具的访问权限
- 从 mempalace_status 响应中学习 AAAK 方言和记忆协议
- 在回答关于过去工作的问题之前搜索宫殿

无需手动配置。直接问：

> "上个月我们关于认证做了什么决定？"

## 替代方案：手动 MCP

如果你更喜欢手动设置而非市场插件：

```bash
claude mcp add mempalace -- python -m mempalace.mcp_server
```

两种方式提供完全相同的功能。插件方式会自动处理服务器生命周期。

## 钩子（Hooks）

设置[自动保存钩子](/guide/hooks.html)，确保在长对话期间记忆被自动保存。
