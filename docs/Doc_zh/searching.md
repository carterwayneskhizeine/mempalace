# 搜索记忆

MemPalace 使用 ChromaDB 的语义向量搜索来查找相关记忆。当你搜索时，你得到的是逐字文本 — 原始措辞，而非摘要。

## 命令行搜索

```bash
# 全局搜索
mempalace search "为什么我们切换到了 GraphQL"

# 按翼（项目）筛选
mempalace search "数据库决策" --wing myapp

# 按房间（主题）筛选
mempalace search "认证决策" --room auth-migration

# 同时按翼和房间筛选
mempalace search "定价" --wing driftwood --room costs

# 获取更多结果
mempalace search "部署流程" --results 10
```

## 搜索原理

- 你的查询使用向量存储的默认模型（默认 ChromaDB 后端使用 all-MiniLM-L6-v2）进行嵌入。
- 嵌入向量通过余弦相似度与所有抽屉进行比较。
- 可选的翼/房间筛选缩小搜索范围 — 这是底层向量存储的标准元数据过滤。
- 返回结果包含相似度分数和来源元数据。

### 为什么范围限定很重要

当单个宫殿包含许多不相关的项目或人员时，翼/房间筛选就很有用。将搜索缩小到特定的翼（或翼 + 房间）意味着向量存储仅在该范围内对候选结果打分，这使得检索在宫殿规模增长时保持可预测性。

这是向量存储的元数据过滤功能，而非新颖的检索机制。把它当作一种操作便利性：人或代理都可以可预测地应用清晰的限定规则。

## 编程式搜索

使用 Python API 进行集成：

```python
from mempalace.searcher import search_memories

results = search_memories(
    query="认证决策",
    palace_path="~/.mempalace/palace",
    wing="myapp",
    room="auth",
    n_results=5,
)

for hit in results["results"]:
    print(f"[{hit['similarity']}] {hit['wing']}/{hit['room']}")
    print(f"  {hit['text'][:200]}")
```

search_memories() 函数返回一个字典：

```python
{
    "query": "认证决策",
    "filters": {"wing": "myapp", "room": "auth"},
    "results": [
        {
            "text": "我们决定将认证迁移到 Clerk，因为...",
            "wing": "myapp",
            "room": "auth-migration",
            "source_file": "session_2026-01-15.md",
            "similarity": 0.892,
        },
        # ...
    ],
}
```

## MCP 搜索

通过 MCP 连接后，你的 AI 会自动搜索：

> "上个月我们关于认证做了什么决定？"

AI 在后台调用 mempalace_search。你再也不用输入搜索命令了。

参见 [MCP 集成](/guide/mcp-integration.html) 了解设置方法。

## 启动上下文（Wake-Up Context）

除了搜索，你还可以加载一个紧凑的世界概览上下文：

```bash
# 加载身份 + 顶层记忆（典型使用约 600-900 tokens）
mempalace wake-up

# 项目级上下文
mempalace wake-up --wing driftwood
```

这会在第一次检索调用之前，加载第 0 层（身份）和第 1 层（核心故事）作为有界的启动上下文。

参见 [记忆栈](/concepts/memory-stack.html) 了解 4 层架构的详细信息。
