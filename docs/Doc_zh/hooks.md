# 自动保存钩子

为 Claude Code 和 Codex 提供的两个钩子，可在工作期间自动保存记忆。无需手动执行"保存"命令。

## 功能说明

| 钩子 | 触发时机 | 行为 |
|------|----------|------|
| Save Hook | 每隔 15 条人类消息 | 阻止 AI，指示它将关键主题/决策/引言保存到宫殿 |
| PreCompact Hook | 上下文压缩前 | 紧急保存 — 强制 AI 在丢失上下文前保存所有内容 |

AI 执行实际的归档操作 — 它了解对话上下文，因此能将记忆分类到正确的翼/大厅/壁橱中。钩子只是告诉它什么时候保存。

## 安装 — Claude Code

在 .claude/settings.local.json 中添加：

```json
{
  "hooks": {
    "Stop": [{
      "matcher": "*",
      "hooks": [{
        "type": "command",
        "command": "/absolute/path/to/hooks/mempal_save_hook.sh",
        "timeout": 30
      }]
    }],
    "PreCompact": [{
      "hooks": [{
        "type": "command",
        "command": "/absolute/path/to/hooks/mempal_precompact_hook.sh",
        "timeout": 30
      }]
    }]
  }
}
```

确保脚本可执行：

```bash
chmod +x hooks/mempal_save_hook.sh hooks/mempal_precompact_hook.sh
```

## 安装 — Codex CLI

在 .codex/hooks.json 中添加：

```json
{
  "Stop": [{
    "type": "command",
    "command": "/absolute/path/to/hooks/mempal_save_hook.sh",
    "timeout": 30
  }],
  "PreCompact": [{
    "type": "command",
    "command": "/absolute/path/to/hooks/mempal_precompact_hook.sh",
    "timeout": 30
  }]
}
```

## 配置

编辑 mempal_save_hook.sh 来修改：

- SAVE_INTERVAL=15 — 保存间隔的消息数。数值越低 = 保存越频繁，数值越高 = 干扰越少。
- STATE_DIR — 钩子状态存储位置（默认为 ~/.mempalace/hook_state/）
- MEMPAL_DIR — 可选。设置为对话目录可在每次保存触发时自动运行 mempalace mine。

## 工作原理

### Save Hook（Stop 事件）

`
用户发送消息 → AI 响应 → Stop 钩子触发
  ↓
  计算记录中的人类消息数
  ↓
  ├── < 15 条（距上次保存）→ 让 AI 停止
  │
  └── ≥ 15 条（距上次保存）→ 阻止 + 保存
  ↓
  AI 保存到宫殿
  ↓
  AI 停止（标志已设置）
`

stop_hook_active 标志可防止无限循环。

### PreCompact Hook

`
上下文窗口满 → PreCompact 触发 → 始终阻止 → AI 保存 → 压缩继续
`

无需计数 — 压缩始终需要保存。

## 调试

```bash
cat ~/.mempalace/hook_state/hook.log
```

输出示例：

`
[14:30:15] Session abc123: 12 exchanges, 12 since last save
[14:35:22] Session abc123: 15 exchanges, 15 since last save
[14:35:22] TRIGGERING SAVE at exchange 15
[14:40:01] Session abc123: 18 exchanges, 3 since last save
`

## 成本

零额外 Token 消耗。钩子是在本地运行的 Bash 脚本，不调用任何 API。唯一的"成本"是 AI 在每个检查点整理记忆时花费的几秒钟。
