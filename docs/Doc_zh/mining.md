# 采集数据

MemPalace 通过**采集（Mining）**来导入数据 — 扫描文件并将内容以逐字方式归档到宫殿的抽屉（Drawer）中。

## 采集模式

### 项目模式（默认）

扫描代码、文档和笔记。默认遵循 .gitignore 规则。

```bash
mempalace mine ~/projects/myapp
```

每个文件会成为一个抽屉，标记所属的翼（Wing，即项目名）和房间（Room，即主题）。房间在 mempalace init 时从你的文件夹结构自动检测。

选项：

```bash
# 覆盖翼名称
mempalace mine ~/projects/myapp --wing myapp

# 忽略 .gitignore 规则
mempalace mine ~/projects/myapp --no-gitignore

# 包含特定被忽略的路径
mempalace mine ~/projects/myapp --include-ignored dist,build

# 限制文件数量
mempalace mine ~/projects/myapp --limit 100

# 预览模式（不实际归档）
mempalace mine ~/projects/myapp --dry-run
```

### 对话模式

索引来自 Claude、ChatGPT、Slack 等工具的对话导出。按对话轮次（人类 + 助手回合）分块。

```bash
mempalace mine ~/chats/ --mode convos
```

自动支持五种聊天格式：

- Claude JSON 导出
- ChatGPT 导出
- Slack 导出
- Markdown 对话
- 纯文本记录

### 通用提取

将对话内容自动分类为五种记忆类型：

```bash
mempalace mine ~/chats/ --mode convos --extract general
```

记忆类型：

- **决策（Decisions）** — 做出的选择、被否决的方案
- **偏好（Preferences）** — 习惯、喜好、观点
- **里程碑（Milestones）** — 完成的会话、达成的目标
- **问题（Problems）** — Bug、阻碍、遇到的问题
- **情感上下文（Emotional Context）** — 反应、担忧、兴奋

## 拆分大文件

一些导出的记录文件会将多个会话合并到一个巨大的文件中。需要先拆分它们：

```bash
# 预览哪些文件会被拆分
mempalace split ~/chats/ --dry-run

# 拆分包含 2 个及以上会话的文件（默认）
mempalace split ~/chats/

# 仅拆分包含 3 个及以上会话的文件
mempalace split ~/chats/ --min-sessions 3

# 输出到不同目录
mempalace split ~/chats/ --output-dir ~/chats-split/
```

> **提示**：在采集对话文件之前，始终先运行 mempalace split。如果文件不需要拆分，该操作不会产生任何影响。

## 多项目设置

将每个项目采集到各自的翼中：

```bash
mempalace mine ~/chats/orion/ --mode convos --wing orion
mempalace mine ~/chats/nova/ --mode convos --wing nova
mempalace mine ~/chats/helios/ --mode convos --wing helios
```

六个月后：

```bash
# 项目内搜索
mempalace search "数据库决策" --wing orion

# 跨项目搜索
mempalace search "限流方案"
# → 会找到你在 Orion 和 Nova 中的方案，并展示差异
```

## 团队使用

采集 Slack 导出和 AI 对话以保存团队历史：

```bash
mempalace mine ~/exports/slack/ --mode convos --wing driftwood
mempalace mine ~/.claude/projects/ --mode convos
```

然后跨人员和项目搜索：

```bash
mempalace search "Soren 冲刺" --wing driftwood
# → 14 条记录：OAuth 重构、暗色模式、组件库迁移
```

## 代理标签

每个抽屉都标记了采集它的代理：

```bash
# 默认代理名称
mempalace mine ~/data/ --agent mempalace

# 自定义代理名称
mempalace mine ~/data/ --agent reviewer
```

此标签供[专用代理](/concepts/agents.html)使用，用于分区记忆。
