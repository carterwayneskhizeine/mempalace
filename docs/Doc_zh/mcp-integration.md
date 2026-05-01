# MCP 集成

MemPalace 通过 [模型上下文协议（MCP）](https://modelcontextprotocol.io/) 提供 29 个工具，使任何兼容 MCP 的 AI 都能完全读写访问你的宫殿。

## 设置

### 设置助手

MemPalace 包含一个设置助手，可以打印适合你环境的确切配置命令：

```bash
mempalace mcp
```

### 手动连接

```bash
claude mcp add mempalace -- python -m mempalace.mcp_server
```

### 指定自定义宫殿路径

```bash
claude mcp add mempalace -- python -m mempalace.mcp_server --palace /path/to/palace
```

现在你的 AI 可以使用所有 29 个工具了。直接问它任何问题：

> "上个月我们关于认证做了什么决定？"

Claude 会自动调用 mempalace_search，获取逐字结果，然后回答你。

## 兼容工具

MemPalace 可与任何支持 MCP 的工具配合使用：

- **Claude Code** — 通过插件原生支持或手动 MCP
- **OpenClaw** — 通过官方技能，参见 [OpenClaw 技能](/guide/openclaw.html)
- **ChatGPT** — 通过 MCP 桥接
- **Cursor** — 原生 MCP 支持
- **Gemini CLI** — 参见 [Gemini CLI 指南](/guide/gemini-cli.html)

## 记忆协议

当 AI 首次调用 mempalace_status 时，它会收到**记忆协议** — 一个行为指南，教会它：

- **启动时**：调用 mempalace_status 加载宫殿概览
- **回答关于任何人、项目或过去事件的问题之前**：先搜索，绝不猜测
- **不确定时**：说"让我查一下"并查询宫殿
- **每次会话后**：写日记条目记录发生了什么
- **当事实发生变化时**：使旧事实失效，添加新事实

这个协议是将存储转化为记忆的关键 — AI 知道在发言前先验证。

## 工具总览

### 宫殿（读取）

| 工具 | 功能 |
|------|------|
| mempalace_status | 宫殿概览 + AAAK 规范 + 记忆协议 |
| mempalace_list_wings | 列出所有翼及其数量 |
| mempalace_list_rooms | 列出翼内的房间 |
| mempalace_get_taxonomy | 完整的翼 → 房间 → 数量树 |
| mempalace_search | 语义搜索，支持翼/房间筛选 |
| mempalace_check_duplicate | 归档前查重 |
| mempalace_get_aaak_spec | AAAK 方言参考 |

### 抽屉（读取）

| 工具 | 功能 |
|------|------|
| mempalace_get_drawer | 按 ID 获取单个抽屉 |
| mempalace_list_drawers | 分页列出抽屉 |

### 宫殿（写入）

| 工具 | 功能 |
|------|------|
| mempalace_add_drawer | 归档逐字内容 |
| mempalace_update_drawer | 更新抽屉内容或元数据 |
| mempalace_delete_drawer | 按 ID 删除 |

### 知识图谱

| 工具 | 功能 |
|------|------|
| mempalace_kg_query | 实体关系查询，支持时间筛选 |
| mempalace_kg_add | 添加事实 |
| mempalace_kg_invalidate | 标记事实为已失效 |
| mempalace_kg_timeline | 按时间线的实体故事 |
| mempalace_kg_stats | 图谱概览 |

### 导航

| 工具 | 功能 |
|------|------|
| mempalace_traverse | 从一个房间跨翼遍历图 |
| mempalace_find_tunnels | 查找连接两个翼的房间 |
| mempalace_graph_stats | 图连通性概览 |

### 隧道

| 工具 | 功能 |
|------|------|
| mempalace_create_tunnel | 创建显式的跨翼隧道 |
| mempalace_list_tunnels | 列出所有显式隧道 |
| mempalace_delete_tunnel | 删除显式隧道 |
| mempalace_follow_tunnels | 从一个房间沿隧道追踪 |

### 代理日记

| 工具 | 功能 |
|------|------|
| mempalace_diary_write | 写入 AAAK 日记条目 |
| mempalace_diary_read | 读取最近的日记条目 |

### 系统

| 工具 | 功能 |
|------|------|
| mempalace_hook_settings | 获取或设置钩子行为 |
| mempalace_memories_filed_away | 检查上一个检查点是否已保存 |
| mempalace_reconnect | 强制重新连接数据库 |

详细的模式和参数参见 [MCP 工具参考](/reference/mcp-tools.html)。
