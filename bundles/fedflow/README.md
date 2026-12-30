# FedFlow

<!-- fedflow:credit -->
根据 Lauren Tan（Poteto）的 [Cursor pstack 0.15.51](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack) 改编，遵循 [MIT 许可](LICENSE)。这是社区适配版。原作者署名和许可保留在 LICENSE 中。
<!-- /fedflow -->

## 快速开始

<!-- fedflow:install -->
在 agent-toolkit 仓库根目录执行 `./install.sh --plugin`，将 fedflow 安装到 Codex 和 Claude Code。仅需一个客户端时追加 codex 或 claude。命令会先构建独立插件，随后使用各客户端的本地市场。已注册市场的 Claude Code 用户也可运行 `claude plugin install fedflow@agent-toolkit`。

Cursor 使用构建出的 `dist/fedflow/cursor/plugins/fedflow`。Claude Code 与 Cursor 包含两个角色。Codex 通过 fed-mode 和 no-comments 加载对应角色说明。OpenCode 可以用 `./install.sh --fedflow opencode` 直接链接技能。
<!-- /fedflow -->

## 怎么使用

<!-- fedflow:intro -->
先读 [命令索引](../../skills/fed-help/SKILL.md)，或从 [Fed 工作模式](../../skills/fed-mode/SKILL.md) 选择 22 套任务流程之一。客户端对命令前缀和自动触发的支持不同，可直接指定技能名。Codex 的入口保留上游显式调用偏好，setup-fedflow 除外。
<!-- /fedflow -->

> 用 fed-mode 排查重复扣库存。项目使用 Java 17 和 Maven。先复现同一订单并发重试，再验证修复后库存只减少一次。不要改对外接口。

> 用 java-best-practices 审查订单模块的异常映射和事务边界。按风险列出代码位置、触发条件和验证办法。

## 移植范围

<!-- fedflow:scope -->
- 按上游文件逐项翻译技能、流程、角色与参考说明。另附[十章指南](../../docs/guide/README.md)和 [Claude Code 适配表](../../docs/harness/claude-code.md)。主入口、帮助、执行角色和配置入口分别为 `fed-mode`、`fed-help`、`fed-agent` 和 `setup-fedflow`。typescript-best-practices 改为 [java-best-practices](../../skills/java-best-practices/SKILL.md)。按目标工程选择 JDK 和测试框架。
<!-- /fedflow -->
- [可运行示例](../../skills/java-best-practices/references/Order.java) 使用 JDK 17。从仓库根目录执行 `java --source 17 skills/java-best-practices/references/Order.java`。
- 保留上游三个 scripts 目录及测试夹具，包含原始英文输出和技术标识。无需为使用普通工作流安装工具。具体工具的依赖见下表。
<!-- fedflow:optional -->
- 模型按宿主已提供的能力选择。专属角色、并行调度、历史检索和外部集成依赖客户端权限。[Benny 自动化](../../automations/benny/README.md)的 3 个辅助技能和模板只在源码仓库的独立目录中，不随插件分发，也不会自动连接外部服务。
<!-- /fedflow -->

| 工具 | 运行条件 |
| --- | --- |
| PR 跟踪 | Bun、已认证的 gh 和 GitHub 仓库。首次运行会按 bun.lock 安装依赖 |
| 状态图 | Node.js 22.18 至 22.x、23.6 及以上，或 Bun 1.1.5 及以上、Deno 2.0 及以上。模型检查另需 TLC 与 Java，证明分析使用 Lean 4.34.1 |
| 工作树审计 | Bash、Git。使用 -b 指定合入分支，脚本只读 |
| 决策日志 | Bash。日志正文用中文，TSV 字段名沿用上游协议 |

<!-- fedflow:repository -->
## 本地检查

从仓库根目录运行 `bash bundles/fedflow/check.sh`，需要 Python 3.9 及以上、JDK 17 及以上和支持直接执行 TypeScript 的 Node.js 版本。检查不连接远端，不需要更改用户配置。

## 维护客户端文档

公共文档中 `fedflow` 注释标记内的内容用于直接阅读源码。构建器按段落名称依次应用 `bundles/fedflow/common.md.in`、非 Cursor 端共用的 `portable.md.in` 和 `integrations/<客户端>/plugins/fedflow/sections.md.in`。后面的定义优先，空段落表示不分发。写命令示例时使用 `/fed-mode` 形式，构建时会为注册的技能加上对应客户端的前缀。修改后运行上面的检查，核实链接、命令前缀和技能目录。

## 核对上游变化

本次移植对应 pstack 0.15.51 的固定提交 `3f7f415a493a0d5d42c8a178469f0146e8e7f6a1`。仓库内的 `bundles/fedflow/upstream.sha256` 记录 643 个源文件。原项目图标不用于 FedFlow，两份上游插件清单对应本地 Cursor 适配，许可证保留英文原件。三端构建只注册公共目录下的 60 个技能，Benny 仅保留在源码仓库，不打包到任何客户端。

在源码仓库根目录运行 `python3 bundles/fedflow/check_upstream.py /path/to/pstack`，传入本地上游目录即可显示新增、移除和内容变化。省略路径时检查本地对应文件、中文内容是否存在，以及工具和图片是否与基准一致。文件检查无法判定翻译语义，更新基准前仍需逐项对照变更。
<!-- /fedflow -->
