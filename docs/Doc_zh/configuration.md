# 配置

## 全局配置

位于 ~/.mempalace/config.json：

```json
{
  "palace_path": "/custom/path/to/palace",
  "collection_name": "mempalace_drawers",
  "people_map": {"Kai": "KAI", "Priya": "PRI"}
}
```

| 配置项 | 默认值 | 说明 |
|--------|--------|------|
| palace_path | ~/.mempalace/palace | ChromaDB 存储抽屉的位置 |
| collection_name | mempalace_drawers | ChromaDB 集合名称 |
| people_map | {} | 实体名称 → AAAK 代码映射 |

## 项目配置

由 mempalace init 在你的项目目录中生成。

### mempalace.yaml

```yaml
wing: myproject
rooms:
  - backend
  - frontend
  - decisions
palace_path: ~/.mempalace/palace
```

### entities.json

```json
{
  "Kai": "KAI",
  "Priya": "PRI"
}
```

翼在 mempalace init 时从以下来源自动检测：

- **目录名称** → 项目翼
- **文件内容中检测到的人员** → 人员翼
- **mine 命令中的显式 --wing 标志** → 自定义翼

## 身份

位于 ~/.mempalace/identity.txt。纯文本格式。成为第 0 层 — 每次会话都会加载。

```text
I am Atlas, a personal AI assistant for Alice.
Traits: warm, direct, remembers everything.
People: Alice (creator), Bob (Alice's partner).
Project: A journaling app that helps people process emotions.
```

> **提示**
>
> 以 AI 的第一人称视角编写身份文件。这将成为 AI 启动时的自我认知。

## 宫殿路径覆盖

所有命令都接受 --palace <path> 来覆盖默认位置：

```bash
mempalace search "查询" --palace /tmp/test-palace
mempalace mine ~/data/ --palace /tmp/test-palace
```

MCP 服务器也接受 --palace：

```bash
python -m mempalace.mcp_server --palace /custom/palace
```

## 环境变量

| 变量 | 说明 |
|------|------|
| MEMPALACE_PALACE_PATH | 覆盖宫殿路径（与 --palace 相同） |
| MEMPAL_DIR | 钩子中用于自动采集的目录 |
