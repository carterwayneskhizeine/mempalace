# 本地模型

MemPalace 可与任何本地 LLM 配合使用 — Llama、Mistral 或任何离线模型。由于本地模型通常还不支持 MCP，有两种方法。

## 启动命令

将你的世界加载到模型上下文中：

```bash
mempalace wake-up > context.txt
# 将 context.txt 粘贴到你本地模型的系统提示中
```

这为你的本地模型提供了一个有界的启动上下文，在当前实现中通常约为 600-900 tokens。包括：

- **第 0 层**：你的身份 — 你是谁，在做什么
- **第 1 层**：宫殿中的关键时刻 — 关键决策、近期工作

获取项目级上下文：

```bash
mempalace wake-up --wing driftwood > context.txt
```

## 命令行搜索

按需查询，将结果输入到你的提示中：

```bash
mempalace search "认证决策" > results.txt
# 在你的提示中包含 results.txt
```

## Python API

用于与本地模型管道进行编程式集成：

```python
from mempalace.searcher import search_memories

results = search_memories(
    "认证决策",
    palace_path="~/.mempalace/palace",
)

# 为模型的上下文格式化结果
context = "\n".join(
    f"[{r['wing']}/{r['room']}] {r['text']}"
    for r in results["results"]
)

# 注入到本地模型的提示中
prompt = f"来自记忆的上下文：\n{context}\n\n用户：我们关于认证做了什么决定？"
```

## AAAK 压缩

使用 [AAAK 方言](/concepts/aaak-dialect.html) 进一步压缩启动上下文：

```bash
mempalace compress --wing myapp --dry-run
```

AAAK 可被任何能读取文本的 LLM 理解 — Claude、GPT、Gemini、Llama、Mistral — 无需解码器。

## 完全离线栈

核心记忆栈可以完全离线运行：

- **ChromaDB** 在你的机器上 — 向量存储和搜索
- **本地模型** 在你的机器上 — 推理和响应
- **AAAK** 用于压缩 — 可选，无云依赖
- 可选的重排序或外部模型集成可能会引入云调用，取决于你如何配置系统
