# 在 Claude Code 使用 FedFlow

技能中沿用 Cursor 的工具名。Claude Code 会话首次使用时先读本页，按表转换。下文 `<fedflow>` 是同时包含 `skills/` 和 `docs/` 的插件根目录。省略没有对应项的 Cursor 字段，并说明。不能传入宿主工具声明拒绝的字段或值。

## 工具

| Cursor | Claude Code |
| --- | --- |
| `Task` | `Agent` |
| `AskQuestion` | `AskUserQuestion`。在没有此工具的 `-p` 模式用纯文本提问 |
| 打开待办或把步骤复制到待办工具 | 有 `TodoWrite` 就使用，否则在回复里维护清单，每阶段更新 |
| 调用另一技能，如 `/名称` 或正文中加粗的技能 | 用 `Read` 读取 `<fedflow>/skills/<名称>/SKILL.md` 并照做。多数技能限制自动调用，`Skill` 工具可能拒绝。指导用户输入时写 `/fedflow:<名称>` |
| `Grep`、`Glob` | 会话没有对应工具时在 `Bash` 中用 `rg` |

## 子智能体字段

| Cursor | Claude Code |
| --- | --- |
| `subagent_type: generalPurpose` | `subagent_type: "general-purpose"` |
| `fed-agent`、`comment-sicko` | `fedflow:fed-agent`、`fedflow:comment-sicko` |
| 角色文件的 `model:` | Cursor 标识不可直传。启动 `fedflow:fed-agent` 时按下表映射成可用的 `model` 和 `effort` |
| `readonly: true` | `subagent_type: "Explore"`。它仍有 Bash 权限，任务中明确“不要编辑文件”，结束后查 `git status` |
| `readonly: false` | `general-purpose`，保留会话 MCP 服务 |
| `environment: "cloud"` | `isolation: "worktree"`，指定要检出的分支或提交 |
| `environment: "local"` | 省略 |
| `cloud_base_branch: <b>` | 要求执行者先检出 `<b>` |
| `run_in_background: true` | 按上游适配约定省略，由宿主负责后台运行和完成通知 |
| `resume` | 新建执行者，在任务中附上前次结果 |
| `file_attachments` | 在任务中列路径 |

## 模型

| Cursor | Claude Code |
| --- | --- |
| `claude-<家族>-<版本>-<档位>[-fast]`，如 `claude-opus-5-5-xhigh` | 对应 `model: "opus"` 和 `effort: "xhigh"`。上游列出 `opus`、`sonnet`、`haiku`、`fable`，仅选本会话实际支持的值。去掉 `-fast` |
| `gemini-*` 等非 Claude 标识 | 省略 `model`，继承会话模型并说明 |
| `auto`、`inherit-parent` | 省略 `model` |
| `~/.cursor/rules/fedflow-models.mdc` | `~/.claude/rules/fedflow-models.md`。新会话通常已加载角色行，未加载则读文件。缺文件或缺行用技能默认值 |
| 角色值 `<模型> <档位>`，如 `opus high` | `model: "opus"` 和 `effort: "high"` |

## 配置技能

Claude Code 会在新会话中读入 `~/.claude/rules/` 的 Markdown 规则。按 [setup-fedflow](../../skills/setup-fedflow/SKILL.md) 执行，调整三处。

- **探测。** 从 Agent 工具声明读取模型和可选推理档位，实际模型写成 `opus xhigh` 等形式。档位放最后，预算步骤就能沿用。
- **默认值。** `claude-opus-5-5-xhigh-fast` 映射为 `opus xhigh`，`claude-opus-5-5-high-fast` 映射为 `opus high`，`claude-fable-5-2-high` 映射为 `fable high`，`gemini-4-neon-xhigh` 映射为 `inherit-parent`。
- **写入。** 获准配置后整份写入 `~/.claude/rules/fedflow-models.md`。省略前置元数据，依次写注释、`# budget` 行和第 5 步的每个角色行。不要把角色表写入 `CLAUDE.md` 或 `AGENTS.md`。

## 路径

| Cursor | Claude Code |
| --- | --- |
| `.cursor/skills/`、`~/.cursor/skills/` | `.claude/skills/`、`~/.claude/skills/` |
| `~/.cursor/plugins/`、`.cursor-plugin/plugin.json` | `~/.claude/plugins/`、`.claude-plugin/plugin.json` |
| `.cursor/rules/*.mdc`、常驻规则 | 优先读 `CLAUDE.md`，没有时主动读 `AGENTS.md`。不依赖自动加载 `.mdc`。模型规则按上表处理 |
| `https://github.com/cursor/plugins/blob/main/pstack/<路径>` | 有本地对应文件就读 `<fedflow>/<路径>`。技能、指南、README 随包提供，无需远端拉取。用户需要外链时给对应 URL |
| `~/.cursor/projects/<slug>/agent-transcripts/` | `~/.claude/projects/<slug>/<session>.jsonl`。工作区路径中的斜杠和点都变成连字符，例如 `/Users/you/proj` 对应 `-Users-you-proj`。目录直属的最新 JSONL 通常是当前会话，核实后读取。子任务记录在 `<session>/subagents/`，只读本工作区 |

## Cursor 专属功能

遇到宿主缺失的专属步骤，回复一行“Claude Code 已跳过〈步骤〉。〈原因〉。”然后继续。不要反复重试或停下来追问。后续若依赖缺失的 URL 或密钥，留占位符并在同一行说明。

| 功能 | 处理方式 |
| --- | --- |
| Cursor Automations 的例程、`update_state`、`api2.cursor.sh/automations` Webhook、例程唤醒、`SendToUser` 请求密钥 | 按上文说明并跳过 |
| Bugbot | GitHub PR 中已有评论按普通评审线程处理，用流程给出的平台命令分类。没有检查或评论时跳过启动、等待和配置步骤 |
| Cursor 云端智能体 | 云端隔离映射为工作树。需要云端仪表盘或专用机器的步骤跳过 |
| 内置 PR 工具 | 在授权内用流程指定的命令，例如 `gh pr create`。这算等效执行，无需报告跳过 |
