# MemPalace 使用指南

日常使用的实践经验总结。覆盖完整工作流：初始化、挖矿、搜索、更新、删除、MCP 接入。

---

## 快速开始

```bash
# 安装（开发模式）
pip install -e ".[dev]"

# 第一步：初始化 — 扫描文件夹结构、检测实体
mempalace init "D:\Doc\link_md" --no-llm --yes --auto-mine

# 第二步：搜索
mempalace search "openclaw"
mempalace search "openclaw" --room openclaw --results 20

# 查看状态
mempalace status
```

---

## Init 选项

```bash
# 快速模式，不使用 LLM（没有本地模型时推荐）
mempalace init "D:\Doc\link_md" --no-llm --yes --auto-mine

# 使用 LLM（需要 Ollama 等本地模型运行中）
mempalace init "D:\Doc\link_md" --yes --auto-mine

# 完全非交互：自动确认实体 + 自动挖矿
mempalace init "D:\Doc\link_md" --yes --no-llm --auto-mine
```

参数说明：

- `--yes` 自动确认所有检测到的实体
- `--auto-mine` 跳过 "是否立即挖矿？" 的提示
- `--no-llm` 禁用 LLM 辅助实体检测（仅用启发式规则）
- 默认 LLM 模型在 `cli.py` 中配置（搜索 `gemma4` 可找到）

---

## Mine 选项

```bash
# 挖矿项目文件（默认模式）
mempalace mine "D:\Doc\link_md"

# 仅预览，不实际写入
mempalace mine "D:\Doc\link_md" --dry-run

# 挖矿对话导出
mempalace mine ~/.claude/projects/xxx --mode convos --wing my_app

# 自定义 wing 名称（默认用文件夹名）
mempalace mine "D:\Doc\link_md" --wing my-notes

# 限制处理文件数
mempalace mine "D:\Doc\link_md" --limit 100
```

---

## 增量更新

Mine 是**增量**的 — 随时可以安全地重新运行：

- 新增文件 → 自动挖矿
- 修改过的文件（mtime 变化）→ 删除旧 drawers，重新挖矿
- 未修改的文件 → 跳过（显示 "already filed"）

**添加或修改了文件后，直接重新 `mempalace mine` 即可。**

### 删除了源文件的情况

Miner 是**只增不减**的 — 它不会感知你从源文件夹中删除了文件。被删文件的旧 drawers 会继续留在 palace 里。清理方法见下方[删除数据](#删除数据)章节。

### 新增子文件夹

- 新文件夹想归入已有 Room → 直接 `mine`，自动处理
- 新文件夹想单独成为新 Room → 先 `init` 重新检测 room 结构，再 `mine`

---

## 搜索

```bash
# 基本搜索
mempalace search "openclaw"

# 限定 wing 或 room
mempalace search "openclaw" --wing link_md
mempalace search "openclaw" --room openclaw

# 返回更多结果
mempalace search "openclaw" --results 20

# 组合过滤
mempalace search "openclaw" --wing link_md --room openclaw --results 20
```

### 搜索返回的是什么

搜索返回的是**单个 drawer**（约 800 字符的文本块），不是完整文件或整个 Room。每条结果包含：

- 所在 Wing / Room
- 来源文件名
- Cosine 相似度 + BM25 分数

如果一个文件被切成 5 个 drawer，搜索可能只命中其中 1-2 个。想看更多上下文，增大 `--results` 参数。

### 搜索不会读取整个 Room

搜索结果仅限于向量 + BM25 匹配到的 drawers。系统不会在匹配后去拉取整个 Room 或完整文件。

---

## 删除数据

MemPalace 没有内置的 CLI 命令来删除 wing 或 room。使用 Python 一行命令：

### 删除整个 wing

```bash
python -c "
from mempalace.backends.chroma import ChromaBackend
from mempalace.config import MempalaceConfig
b = ChromaBackend()
col = b.get_collection(MempalaceConfig().palace_path, 'mempalace_drawers')
ids = col.get(where={'wing':'link_md'}, include=[]).get('ids', [])
col.delete(ids=ids) if ids else None
print(f'Deleted {len(ids)} drawers') if ids else print('No drawers found')
"
```

### 删除 wing 下的某个 room

```bash
python -c "
from mempalace.backends.chroma import ChromaBackend
from mempalace.config import MempalaceConfig
b = ChromaBackend()
col = b.get_collection(MempalaceConfig().palace_path, 'mempalace_drawers')
ids = col.get(where={'\$and':[{'wing':'link_md'},{'room':'openclaw'}]}, include=[]).get('ids', [])
col.delete(ids=ids) if ids else None
print(f'Deleted {len(ids)} drawers') if ids else print('No drawers found')
"
```

### 完整重建流程（清空 + 重新挖矿）

```bash
# 1. 删除 wing（用上面的 Python 命令）

# 2. 重新 init，检测新的 room 结构
mempalace init "D:\Doc\link_md" --no-llm

# 3. 重新挖矿
mempalace mine "D:\Doc\link_md"
```

---

## MCP 接入

MemPalace 是标准 MCP 服务器，任何支持 MCP 协议的客户端都能接入。

### 获取接入命令

```bash
mempalace mcp
```

### 接入 OpenClaw

```bash
openclaw mcp set mempalace '{"command":"C:\\Users\\gotmo\\.conda\\envs\\mempalace\\python.exe","args":["-m","mempalace.mcp_server"]}'
```

查找你的 conda 环境 Python 路径：

```bash
conda run -n mempalace where python
# 输出第一个就是：C:\Users\gotmo\.conda\envs\mempalace\python.exe
```

### MCP 服务器提供了什么

MCP 服务器暴露的是**工具**（不是 CLI 命令）。接入的 AI 模型能看到：

| 工具 | 用途 |
|------|------|
| `mempalace_search` | 语义搜索，可限定 wing/room |
| `mempalace_add_drawer` | 写入原文内容到 wing/room |
| `mempalace_get_drawer` | 按 ID 获取单个 drawer |
| `mempalace_list_drawers` | 分页列出 drawers |
| `mempalace_update_drawer` | 更新 drawer 内容或元数据 |
| `mempalace_delete_drawer` | 按 ID 删除 drawer |
| `mempalace_diary_write` | 写带时间戳的日记条目 |
| `mempalace_diary_read` | 读取日记条目 |
| `mempalace_kg_add` | 添加知识图谱关系 |
| `mempalace_kg_query` | 查询知识图谱 |
| `mempalace_status` | Palace 概览 |

AI 模型只能看到工具名 + 描述 + 参数格式。它**看不到** CLI 用法或架构说明。如果希望 AI 更好地使用 MemPalace，需要在 system prompt 中补充说明。

### 通过 AI 添加记忆

MCP 接入后，直接跟 AI 说：

> "把这段内容记到 link_md 的 openclaw 房间：……"

AI 会调用 `mempalace_add_drawer`，传入 wing、room 和内容。

---

## 已知限制

- **不支持图片** — 仅处理纯文本文件（`.txt`、`.md`、`.py`、`.json`、`.yaml` 等）
- **不会自动清理** — 删除源文件后，旧的 drawers 仍然留在 palace 中
- **搜索返回的是片段** — 不是完整文件；大文件的内容可能分散在多条结果中
- **Miner 只增不减** — 可以安全地重复运行，但不会删除旧数据
- **conda run 不支持交互式输入** — 如果做脚本工具，直接用 conda 环境的 python.exe 绝对路径，不要用 `conda run`
