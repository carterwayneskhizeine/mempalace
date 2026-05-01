# 快速开始

## 安装

从 PyPI 安装 MemPalace：

```bash
pip install mempalace
```

> **安全警告**
>
> 域名 mempalace.tech 是一个品牌抢注站点，与本项目无关。该站点已知会运行广告重定向和潜在恶意软件。MemPalace 的官方发布仅通过 [GitHub 仓库](https://github.com/MemPalace/mempalace) 和 [PyPI](https://pypi.org/project/mempalace/) 提供。切勿从非官方域名安装二进制文件或脚本。

### 系统要求

- Python 3.9+
- chromadb>=0.5.0（自动安装）
- pyyaml>=6.0（自动安装）

核心本地工作流无需 API Key。安装完成后，主要的数据存储和检索路径均在本地运行。

### 从源码安装

```bash
git clone https://github.com/MemPalace/mempalace.git
cd mempalace
pip install -e ".[dev]"
```

## 快速上手

三步走：初始化、采集、搜索。

### 1. 初始化你的记忆宫殿

mempalace init 需要一个项目目录来扫描。传入路径，或使用 . 表示当前目录。

```bash
mempalace init ~/projects/myapp

# 或者在项目目录内运行：
mempalace init .
```

此命令会扫描你的项目目录并：

- 从文件内容中检测人员和项目
- 根据你的文件夹结构创建房间（Room）
- 确保 ~/.mempalace/ 配置目录存在

### 2. 采集你的数据

```bash
# 采集项目文件（代码、文档、笔记）
mempalace mine ~/projects/myapp

# 采集对话导出（Claude、ChatGPT、Slack）
mempalace mine ~/chats/ --mode convos

# 采集并自动分类为记忆类型
mempalace mine ~/chats/ --mode convos --extract general
```

两种采集模式加一种提取策略：

- **projects** — 代码和文档，自动检测房间
- **convos** — 对话导出，按对话轮次分块
- **general 提取** — 用于对话采集的 --extract general 选项，将内容分类为决策、偏好、里程碑、问题和情感上下文

### 3. 搜索

```bash
mempalace search "为什么我们切换到了 GraphQL"
```

这样你就拥有了一个可用的本地记忆索引。

## 接下来会发生什么

一次性设置完成后，你无需再手动运行 MemPalace 命令。你的 AI 通过 [MCP 集成](/guide/mcp-integration.html) 或 [Claude Code 插件](/guide/claude-code.html) 来为你使用它。

直接问你的 AI 任何问题：

> "上个月我们关于认证做了什么决定？"

它会在后台自动调用 mempalace_search，获取逐字结果，然后回答你。你再也不用手动输入 mempalace search 了。

## 下一步

- [采集数据](/guide/mining.html) — 深入了解采集模式
- [MCP 集成](/guide/mcp-integration.html) — 连接到 Claude、ChatGPT、Cursor、Gemini
- [记忆宫殿](/concepts/the-palace.html) — 理解翼、房间、大厅和隧道
