# agent-toolkit

在同一处维护 Skill 和角色。各客户端分别使用自己的插件清单。

| 目录 | 内容 |
| --- | --- |
| skills/ | 公共 Skill，每个 Skill 独立一个目录 |
| agents/ | 公共角色指令 |
| [bundles/pstack-java/](bundles/pstack-java/README.md) | pstack 的技能清单、构建脚本、许可和检查 |
| [integrations/codex/](integrations/codex/) | Codex 市场和插件清单 |
| [integrations/claude/](integrations/claude/) | Claude Code 市场和插件清单 |
| [integrations/cursor/](integrations/cursor/) | Cursor 插件清单 |
| integrations/opencode/ | OpenCode 专用配置 |
| rules/、evals/ | 共用规则与评估用例 |

## pstack Java 开发工作流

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
| 交付上线 | `poteto-mode` 内置流程 | PR、CI、合并与交付 |
| 持续改进 | `reflect`、`correct` | 复盘并沉淀经验 |

### 核心入口

**[`poteto-mode`](skills/poteto-mode/SKILL.md) 是整个工作流的总调度入口。** 它会根据任务类型选择相应的工作流程和工程原则。例如，你可以直接说：

> 使用 poteto-mode，帮我实现一个支持高并发、幂等的订单创建接口。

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

用 `--plugin` 选择原生插件，`--pstack-java` 选择 pstack 软链接，`--links` 选择规则和个人技能。卸载时使用与安装相同的选项。例如，管理 Codex 中的原生插件可以分别执行以下命令。

```sh
./status.sh --plugin codex
./update.sh --plugin codex
./uninstall.sh --plugin codex --dry-run
```

确定要卸载时去掉 `--dry-run`。卸载原生插件保留本地市场、构建目录和全局规则。若全局规则中写有默认使用 poteto-mode 的要求，卸载后需按实际需求调整。更新使用本地文件，不执行 Git 拉取。插件更新后请开启新会话。

软链接卸载仅处理直接指向本仓库对应路径的链接。有唯一匹配备份时自动恢复。如果目标已被替换或存在多份备份，脚本保留现场并报告路径。遇到冲突或执行失败会返回非零退出码。

## 安装 pstack Java 中文版

在仓库根目录运行。需要 Python 3.9 及以上和对应客户端的命令行工具。

```sh
./install.sh --dry-run --plugin
./install.sh --plugin
```

默认给 Codex 和 Claude Code 注册本地市场 agent-toolkit 并安装 pstack-java。单独安装可用 `./install.sh --plugin codex` 或 `./install.sh --plugin claude`。这一路径不修改全局规则。保留本地市场目录，供客户端后续访问。

只构建三端插件可运行 `python3 bundles/pstack-java/build.py`。产物在 `dist/pstack-java/<客户端>/plugins/pstack-java/`，重新构建会替换上次生成的内容。Cursor 使用其中的 cursor 目录下的插件包。

## 用软链接维护源码

```sh
./install.sh --dry-run
./install.sh codex claude opencode
./install.sh --pstack-java opencode
```

默认模式链接全局 AGENTS.md 与未列入 pstack 清单的个人技能。`--pstack-java` 只链接清单里的技能，不注册插件或修改全局规则。两种软链接模式都支持选择客户端，省略时选择全部三端。同一客户端建议只选一种 pstack 安装方式，避免重复加载。

软链接直接读取公共源码，不包含构建时生成的客户端配置。需要 pstack 的显式调用策略时使用原生插件。Codex 构建从各技能的一级标题提取显示名称，按[配置模板](integrations/codex/plugins/pstack-java/openai.yaml.template)生成 `agents/openai.yaml`。Claude Code 和 Cursor 构建将调用策略写入各自的技能文件头。三端均保留 `setup-pstack` 的默认调用方式。

软链接遇到同名项默认跳过并报告冲突。显式指定 `--backup` 会先把冲突项移到客户端目录里的 agent-toolkit-backups/。凭据通过客户端或环境变量提供。

## 管理脚本测试

运行 `bash tests/lifecycle.sh` 测试软链接、备份与恢复。已安装 Codex 和 Claude Code 命令行时，可用 `bash tests/lifecycle.sh --native` 追加原生插件的安装、更新和卸载测试。测试使用临时仓库和独立的客户端配置目录。
