# OpenClaw 技能

MemPalace 为 [OpenClaw](https://github.com/openclaw/openclaw) 提供了官方技能，让你可以轻松地为 ClawHub 代理提供对宫殿声明式记忆和知识图谱的完全访问。

## 安装

该技能内置于 MemPalace 的 integrations/openclaw 目录中。

你可以通过 CLI 将 MemPalace 作为 MCP 服务器添加到 OpenClaw：

```bash
openclaw mcp set mempalace '{"command":"python3","args":["-m","mempalace.mcp_server"]}'
```

或直接编辑 OpenClaw 配置：

```json
{
  "mcpServers": {
    "mempalace": {
      "command": "python3",
      "args": ["-m", "mempalace.mcp_server"]
    }
  }
}
```

## 工作原理

连接后，OpenClaw 代理将获得所有 29 个工具以及**记忆协议** — 一个严格的行为指南，指示它们应该：

- **绝不猜测**：在自信回答之前，先查询 mempalace_search 或 mempalace_kg_query。
- **维护代理日记**：通过 mempalace_diary_write 写入日记来保持会话间的连续性。
- **管理知识图谱**：当事实发生变化时，使用 mempalace_kg_add 和 mempalace_kg_invalidate 更新声明式事实。

通过将 OpenClaw 连接到 MemPalace，你可以在同一工作流中获得自主代码执行和持久的高召回率记忆。
