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

## 安装 pstack Java 中文版

在仓库根目录运行。需要 Python 3.9 及以上和对应客户端的命令行工具。

```sh
./install.sh --dry-run --plugin
./install.sh --plugin
```

默认给 Codex 和 Claude Code 注册本地市场 agent-toolkit 并安装 pstack-java。单独安装可用 `./install.sh --plugin codex` 或 `./install.sh --plugin claude`。这一路径不修改全局规则。源码更新后重新执行安装命令，并开启新会话。保留本地市场目录，供客户端后续访问。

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
