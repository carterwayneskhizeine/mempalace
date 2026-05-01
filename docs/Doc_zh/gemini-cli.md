# Gemini CLI

MemPalace 与 [Gemini CLI](https://github.com/google/gemini-cli) 原生兼容，后者会自动处理 MCP 服务器和保存钩子。

## 前置要求

- Python 3.9+
- Gemini CLI 已安装并配置完成

## 安装

```bash
# 克隆仓库
git clone https://github.com/MemPalace/mempalace.git
cd mempalace

# 创建虚拟环境
python3 -m venv .venv

# 安装依赖
.venv/bin/pip install -e .
```

## 初始化宫殿

```bash
.venv/bin/python3 -m mempalace init .
```

### 身份和项目配置（可选）

你可以选择创建或编辑以下文件：

- ~/.mempalace/identity.txt — 描述你角色和关注点的纯文本
- ./mempalace.yaml — 由 mempalace init 创建的每个项目的 MemPalace 配置
- ./entities.json — 每个项目的实体映射，供 AAAK 压缩使用

## 连接到 Gemini CLI

将 MemPalace 注册为 MCP 服务器：

```bash
gemini mcp add --scope user mempalace \
  -- /absolute/path/to/mempalace/.venv/bin/python -m mempalace.mcp_server
```

> **警告**
>
> 使用 Python 二进制文件的绝对路径，以便服务器可以从任何工作目录启动。-- 分隔符防止 Gemini 将 -m mempalace.mcp_server 解析为自己的标志。

## 启用自动保存

在 ~/.gemini/settings.json 中添加 PreCompress 钩子：

```json
{
  "hooks": {
    "PreCompress": [
      {
        "matcher": "*",
        "hooks": [
          {
            "type": "command",
            "command": "/absolute/path/to/mempalace/hooks/mempal_precompact_hook.sh"
          }
        ]
      }
    ]
  }
}
```

确保钩子脚本可执行：

```bash
chmod +x hooks/*.sh
```

## 使用

连接后，Gemini CLI 会自动：

- 启动时启动 MemPalace 服务器
- 使用 mempalace_search 查找相关的过去讨论
- 使用 PreCompress 钩子在上下文压缩前保存记忆

### 手动采集

采集现有代码或文档：

```bash
.venv/bin/python3 -m mempalace mine /path/to/your/project
```

### 验证

在 Gemini CLI 会话中：

- /mcp list — 验证 mempalace 状态为已连接（CONNECTED）
- /hooks panel — 验证 PreCompress 钩子处于活动状态
