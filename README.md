# agent-toolkit

在同一处维护 Skill 和角色。各客户端分别使用自己的插件清单。

| 目录 | 内容 |
| --- | --- |
| skills/ | 公共 Skill，每个 Skill 独立一个目录 |
| agents/ | 公共角色指令 |
| [bundles/](bundles/) | 每套插件独立一个目录，包含技能清单和元数据，见 [fedflow](bundles/fedflow/README.md) |
| [integrations/codex/](integrations/codex/) | Codex 市场和插件清单 |
| [integrations/claude/](integrations/claude/) | Claude Code 市场和插件清单 |
| [integrations/cursor/](integrations/cursor/) | Cursor 插件清单 |
| integrations/opencode/ | OpenCode 专用配置 |
| rules/、evals/ | 共用规则与评估用例 |

## FedFlow 开发工作流

从[十章使用指南](docs/guide/README.md)开始，或直接查[命令索引](skills/fed-help/SKILL.md)、[Claude Code 适配表](docs/harness/claude-code.md)、[上游 README 中文版](docs/upstream.md)和[移植说明](bundles/fedflow/README.md)。[Benny 自动化](automations/benny/README.md)仅保留在源码仓库，三个客户端均不打包。

| 阶段 | 对应 Skill | 主要职责 |
| --- | --- | --- |
| 需求理解 | `in-your-own-words`、`sharpen` | 理解需求、澄清目标 |
| 架构设计 | `architect`、`arena` | 设计接口、比较技术方案 |
| 任务拆解 | `figure-it-out`、`swarm` | 拆分任务、并行开发 |
| 编码实现 | `java-best-practices` | Java 开发规范 |
| 测试驱动 | `tdd` | 先验证失败，再修复 |
| 代码审查 | `interrogate`、`no-comments` | 对抗式评审、代码质量检查 |
| 性能优化 | `benchmark-checklist` | 性能分析与验证 |
| 风险评估 | `blast-radius` | 评估改动影响范围 |
| 交付上线 | `fed-mode` 内置流程 | PR、CI、合并与交付 |
| 持续改进 | `reflect`、`correct` | 复盘并沉淀经验 |

### 核心入口

**[`fed-mode`](skills/fed-mode/SKILL.md) 是整个工作流的总调度入口。** 它会根据任务类型选择相应的工作流程和工程原则。例如，你可以直接说：

> 使用 fed-mode，帮我实现一个支持高并发、幂等的订单创建接口。

### 客户端命令

三端共用一套技能源码。构建时按客户端生成命令示例、安装文档、模型配置和角色说明。插件内只保留当前客户端的用法。

| 客户端 | 工作流入口 | 帮助 | 配置 |
| --- | --- | --- | --- |
| Codex | `$fed-mode` | `$fed-help` | `$setup-fedflow` |
| Claude Code | `/fedflow:fed-mode` | `/fedflow:fed-help` | `/fedflow:setup-fedflow` |
| Cursor | `/fed-mode` | `/fed-help` | `/setup-fedflow` |

### 当前体系的组成

- **60 个 Skill**，包含 24 条工程原则
- **22 套工作流程**
- **2 个 Agent 角色**
- **3 套客户端插件适配**，覆盖 Codex、Claude Code 和 Cursor
- **1 套统一安装和版本管理机制**

## 管理安装

四个脚本共用 Python 3.9 及以上版本。可指定一个或多个客户端，支持 `codex`、`claude`、`opencode`。原生插件仅支持前两者。加 `--dry-run` 可预览操作，`--help` 查看参数。

| 命令 | 默认行为 |
| --- | --- |
| `./status.sh` | 查看各客户端的原生插件版本、启用状态和软链接数量 |
| `./install.sh` | 链接全局规则与个人技能 |
| `./update.sh` | 从当前工作树更新已启用的原生插件，补齐已有软链接组，清理已删除的个人技能链接 |
| `./uninstall.sh` | 移除本仓库的全局规则与个人技能链接，恢复对应备份 |

### 按名称选择插件

用 `--plugin 插件名` 只操作指定的整套插件。插件名和客户端分别指定，省略客户端时会同时处理 Codex 和 Claude Code。用 `--list-plugins` 查看仓库提供的插件，用 `./status.sh` 查看安装情况。

```sh
./status.sh --list-plugins
./install.sh --plugin fedflow codex
./status.sh --plugin fedflow codex
./update.sh --plugin fedflow codex
./uninstall.sh --plugin fedflow codex --dry-run
```

确定要卸载时去掉 `--dry-run`。卸载原生插件保留本地市场、构建目录和全局规则。若全局规则中写有默认使用 fed-mode 的要求，卸载后需按实际需求调整。更新使用本地文件，不执行 Git 拉取。插件更新后请开启新会话。

旧命令 `./install.sh --plugin codex` 仍只选择 `fedflow`。如果需要切换到另一套，先安装并验证新插件，再按名称卸载旧插件。安装新插件会保留已安装的其他插件。

### 添加另一套插件

以假设的 `potato-2` 为例，创建 `bundles/potato-2/`，放入以下两个文件即可使用共享构建脚本。插件名使用小写英文、数字和连字符，避开客户端名称。

- `skills.txt` 每行一个 `skills/` 下的目录名，列出所需技能及其依赖。不同插件可引用同一份技能源码。
- `plugin.json` 中的名称须与目录名一致。下面是最小示例。

```json
{
  "name": "potato-2",
  "version": "1.0.0",
  "description": "第二套开发工作流。"
}
```

登记后执行 `./install.sh --plugin potato-2 codex` 即可只安装第二套。各套插件分别使用独立的本地市场和 `dist/<插件名>/<客户端>/` 构建目录。需要客户端专属配置时，在 `integrations/<客户端>/plugins/<插件名>/.<客户端>-plugin/plugin.json` 提供完整清单，构建时优先使用它。

软链接卸载仅处理直接指向本仓库对应路径的链接。有唯一匹配备份时自动恢复。如果目标已被替换或存在多份备份，脚本保留现场并报告路径。遇到冲突或执行失败会返回非零退出码。

## 安装 FedFlow

原插件 `java-dev-flow` 已更名为 `fedflow`。主入口为 `fed-mode`，帮助为 `fed-help`，角色为 `fed-agent`，配置入口为 `setup-fedflow`。若已有旧版，先确认 `agent-toolkit` 仅指向本仓库旧版的本地市场，再在对应客户端执行一次迁移。全局规则若引用旧插件名或旧入口 poteto-mode，也请同步替换。

```sh
# Codex
codex plugin remove java-dev-flow@agent-toolkit
codex plugin marketplace remove agent-toolkit
./install.sh --plugin fedflow codex

# Claude Code
claude plugin uninstall java-dev-flow@agent-toolkit --scope user --keep-data
claude plugin marketplace remove agent-toolkit
./install.sh --plugin fedflow claude
```

### 首次安装

在仓库根目录运行。需要 Python 3.9 及以上和对应客户端的命令行工具。

```sh
./install.sh --dry-run --plugin
./install.sh --plugin
```

默认给 Codex 和 Claude Code 注册本地市场 agent-toolkit 并安装 fedflow。单独安装可用 `./install.sh --plugin codex` 或 `./install.sh --plugin claude`。这一路径不修改全局规则。保留本地市场目录，供客户端后续访问。

只构建三端插件可运行 `python3 bundles/fedflow/build.py`。产物在 `dist/fedflow/<客户端>/plugins/fedflow/`，重新构建会替换上次生成的内容。Cursor 使用其中的 cursor 目录下的插件包。

## 用软链接维护源码

```sh
./install.sh --dry-run
./install.sh codex claude opencode
./install.sh --fedflow opencode
```

默认安装模式和 `--links` 链接全局 AGENTS.md 与未列入任何插件清单的个人技能。`--fedflow` 只链接 FedFlow 清单里的技能，不注册插件或修改全局规则。两种软链接模式都支持选择客户端，省略时选择全部三端。同一客户端建议只选一种 FedFlow 安装方式，避免重复加载。

软链接直接读取公共源码，不包含构建时生成的客户端配置。需要 FedFlow 的显式调用策略时使用原生插件。Codex 构建从各技能的一级标题提取显示名称，按[配置模板](integrations/codex/plugins/fedflow/openai.yaml.template)生成 `agents/openai.yaml`。Claude Code 和 Cursor 构建将调用策略写入各自的技能文件头。三端均保留 `setup-fedflow` 的默认调用方式。

软链接遇到同名项默认跳过并报告冲突。显式指定 `--backup` 会先把冲突项移到客户端目录里的 agent-toolkit-backups/。凭据通过客户端或环境变量提供。

## 管理脚本测试

运行 `bash tests/lifecycle.sh` 测试软链接、备份与恢复。已安装 Codex 和 Claude Code 命令行时，可用 `bash tests/lifecycle.sh --native` 追加原生插件的安装、更新和卸载测试。测试使用临时仓库和独立的客户端配置目录。
