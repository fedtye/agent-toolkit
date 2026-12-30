---
name: fed-help
description: 帮助用户配置 FedFlow、使用 /fed-mode，并为任务选择合适的技能、流程或原则。在 /fed-help 后面直接提问。
---

# FedFlow 使用帮助

回答用户关于 FedFlow 的问题，给一条可以直接发送的提示词，附上答案来源文件的链接。只咨询用法时不要开始执行任务。实际运行会消耗令牌，让用户自己决定是否发送提示词。

“用 FedFlow 修复这个缺陷”这类消息是在要求工作。阅读 [fed-mode](../fed-mode/SKILL.md) 并按它执行。<!-- fedflow:mode-tip -->在 Cursor 中可顺带提醒一次，自定义模式可以让它持续生效。
<!-- /fedflow -->

本文把问题映射到技能和指南。细节以目标文件为准，引用前先读，遇到冲突也以它为准。本地插件链接可能无法直接打开，优先提供用户可访问的源文件。FedFlow 仓库链接用 `https://github.com/fedtye/agent-toolkit/blob/main/` 加仓库相对路径。<!-- fedflow:upstream -->涉及原版时用 `https://github.com/cursor/plugins/blob/main/pstack/` 加原路径。
<!-- /fedflow -->

## 弄清需求

根据消息和对话推断需求。“哪个技能会审查 PR？”等具体问题直接进入对应部分。如果仍不清楚，只问一道选择题，随后只回答所选部分。

- 安装与设置
- 用 `/fed-mode` 开始任务
- 根据场景选技能
- 纠正跑偏的任务
- 个性化 FedFlow

检查会影响答案的状态。只有会改变答案时才提起。

<!-- fedflow:help-model -->
- Cursor 缺少 `~/.cursor/rules/fedflow-models.mdc`，意味着没有生效的 `/setup-fedflow` 角色规则，各角色采用默认值。其他宿主查各自的规则。
<!-- /fedflow -->
- 项目里没有 `verify-*` 技能或其他应用操作工具，智能体就没有现成脚本来驱动应用。用户询问如何证明改动有效时，提到 `/create-verification-skill`。
- 项目缺少形式化验证技能时，不要假定已经验证了测试范围外的性质。遇到竞态、不变量或其他测试罕见场景，提到 `/create-formal-verification-skill`。已有该技能，且覆盖代码在它记录的最后同步提交后有变化时，若问题涉及该代码，提示 `/maintain-formal-verification-skill`。

模型规则缺失且会影响回答时，询问是否现在为各角色选模型和推理预算。适用情况包括新用户、配置或费用问题、答案取决于实际使用的模型。每个会话至多问一次。需求也不清楚时合并提问。提供两个选项。

- 现在配置。给出 `/setup-fedflow`，同时回答原问题。
- 稍后配置。回答原问题，补一句在运行 `/setup-fedflow` 前各角色沿用默认模型。

## 安装与设置

<!-- fedflow:help-install -->
1. 在 agent-toolkit 仓库根目录用 `./install.sh --plugin fedflow` 安装 Codex 和 Claude Code 版本。Cursor 使用构建出的本地插件，安装方式见 [README](../../README.md)。Cursor 原版可通过聊天中的 `/add-plugin pstack` 或侧栏 Customize 安装，那是上游版本。
<!-- /fedflow -->
2. 运行 [配置角色模型](../setup-fedflow/SKILL.md)。选择推理预算，映射各角色模型，确认是否保存规则。若项目尚无对应技能，再分别询问一次是否生成应用验证技能和形式化验证技能。
3. 用 `/fed-mode`、目标和一个能判断通过或失败的检查开始实际任务。

单独安装插件不会主动开始工作。默认仅 `/setup-fedflow` 可按自然语言自动匹配。若全局规则已指定开发任务默认用 `fed-mode`，新任务会按规则进入流程。详见 [README](../../README.md) 和 [指南第 1 章](../../docs/guide/01-setup.md)。可按 [提问方法](references/prompting.md) 帮用户拟第一条提示词。

如果关心成本，说明令牌花在哪里、怎样减少。子智能体和评审小组会额外消耗令牌。重跑 `/setup-fedflow`，选更小的预算或更便宜的模型。将角色设为 `auto` 或 `inherit-parent` 可跟随对话模型，在自动模式或低成本模型上有助于降低费用。小组列表每项启动一个子智能体，缩短列表就能减少人数。把完整流程留给需要严格验证的工作。

<!-- fedflow:platform -->
原版为 Cursor 设计，FedFlow 同时适配 Claude Code 和 Codex。已注册 agent-toolkit 市场的 Claude Code 可以用 `/plugin install fedflow@agent-toolkit`，命令带 `fedflow:` 前缀，如 `/fedflow:fed-mode`。见 [Claude Code 适配说明](../../docs/harness/claude-code.md)。Bugbot、Automations 等 Cursor 专属能力不可用时，跳过依赖该能力的步骤，简述原因。

其他工具也能读取 Agent Skills 格式。许多流程技能，包括 `/fed-mode`、`/how` 和 `/teach`，会按宿主能力和授权委派，有些需要按角色指定模型。自定义模式和 `/loop` 是 Cursor 功能，在其他宿主上这些部分可能无法直接运行。
<!-- /fedflow -->

## 用 `/fed-mode` 开始任务

`/fed-mode` 根据任务选择流程，把流程步骤复制到待办列表，再按需运行其他技能。好提示词说清目标和验收方法。手写技能序列容易漏掉或打乱流程保留的步骤。替用户起草前先读 [提问方法](references/prompting.md)，示例见 [指南第 2 章](../../docs/guide/02-fed-mode.md)。

<!-- fedflow:persistence -->
在 Cursor 中，持续生效与否取决于启动方式。

- 输入 `/fed-mode` 后直接按 Enter，仅把技能附到这一条消息上。对话继续后效果逐渐减弱。
- 在 Mac 按 Option+Enter，Windows 按 Alt+Enter，或在技能条目选 Use as Mode，把它设为自定义模式。退出前每轮都保留在上下文中，日常闲聊可以退出。
- Cursor 文档列出在 Agents 窗口和 CLI 中使用自定义模式。其他地方如果没有常驻规则，就在每个新任务开头写 `/fed-mode`。

遇到这个问题时附 [Cursor 技能文档](https://cursor.com/docs/skills)。对话中说“新任务”，模式会重新匹配流程。`/fed-mode` 已为流程步骤直接启动的子智能体选用 `fed-agent`。自己委派时，若宿主支持且已获授权，使用 `subagent_type: "fed-agent"` 可以获得相同风格。
<!-- /fedflow -->

## 选择技能

默认推荐 `/fed-mode`，它会按流程需要调用多数其他技能。用户希望比默认流程多做或少做某件事时，再直接点名技能。推荐前先读对应文件，并给一个提示词示例。

| 用户想做什么 | 技能 |
| --- | --- |
| 严谨地完成一项有一定复杂度的任务 | [`/fed-mode`](../fed-mode/SKILL.md) |
| 动手前确认智能体理解了目标和问题 | [`/in-your-own-words`](../in-your-own-words/SKILL.md) |
| 加深待发送提示词的专业程度，补入顶尖从业者会用的原始材料、方法与独立核验。只返回提示词，不扩大范围或执行任务 | [`/sharpen`](../sharpen/SKILL.md) |
| 学习描述当前工作的专业词汇，包括相邻领域术语，核验每个引用来源并用这些术语改写描述 | [`/reframe`](../reframe/SKILL.md) |
| 了解当前代码如何运行或新增代码该放哪里 | [`/how`](../how/SKILL.md) |
| 追查代码为何这样设计或某个数字从何而来 | [`/why`](../why/SKILL.md) |
| 听懂一项改动或一个子系统 | [`/teach`](../teach/SKILL.md) |
| 回顾自己最近在特定主题上的工作 | [`/recall`](../recall/SKILL.md) |
| 用白话和小图回顾本会话上一条用户消息后的变化，列清等待用户决定的事项，让用户只看回复就能决策 | [`/ketchup`](../ketchup/SKILL.md) |
| 用带字幕的短幻灯视频完成同样回顾，在视频下方用文字列出待决事项 | [`/ketchup-video`](../ketchup-video/SKILL.md) |
| 了解小改动可能破坏哪些差异之外的地方 | [`/blast-radius`](../blast-radius/SKILL.md) |
| 在跨越函数边界的改动前确定类型与模块结构 | [`/architect`](../architect/SKILL.md) |
| 多人独立尝试同一任务，再合并最优部分 | [`/arena`](../arena/SKILL.md) |
| 用云端智能体分片并行检查或竞速 | [`/swarm`](../swarm/SKILL.md) |
| 让不同模型审查差异，尝试找出反例 | [`/interrogate`](../interrogate/SKILL.md) |
| 有低成本本地测试时，先写失败测试再修复 | [`/tdd`](../tdd/SKILL.md) |
| 阅读或修改 .java 文件时应用 Java 规范 | [`/java-best-practices`](../java-best-practices/SKILL.md) |
| 审查前让没有写过这些注释的人清理注释 | [`/no-comments`](../no-comments/SKILL.md) |
| 去掉文字中机械的 AI 痕迹 | [`/unslop`](../unslop/SKILL.md) |
| 按标准撰写文档、RFC、README、PR 描述或提交消息 | [`/technical-writing`](../technical-writing/SKILL.md) |
| 用通俗的话重说上一条回复 | [`/bro`](../bro/SKILL.md) |
| 让智能体通过脚本操作应用，证明实际行为 | [`/create-verification-skill`](../create-verification-skill/SKILL.md) |
| 更新验证技能和功能地图，使之重新符合应用现状 | [`/maintain-verification-skill`](../maintain-verification-skill/SKILL.md) |
| 形式化验证竞态、不变量或其他测试罕能覆盖的性质 | [`/create-formal-verification-skill`](../create-formal-verification-skill/SKILL.md) |
| 在覆盖代码变化后同步形式化验证，区分模型过时和真实缺陷 | [`/maintain-formal-verification-skill`](../maintain-formal-verification-skill/SKILL.md) |
| 用 Mermaid 展示 TLA+ 模型或 Lean 4 证明，标出到每个违规状态或未证缺口的最短路径 | [`/statechart`](../statechart/SKILL.md) |
| 汇报性能数字或据此行动前核验可信度 | [`/benchmark-checklist`](../benchmark-checklist/SKILL.md) |
| 执行大型或跨领域的改动，或安排离开后回来审查的任务 | [`/figure-it-out`](../figure-it-out/SKILL.md) |
| 运行时保留决策日志，事后审阅 | [`/show-me-your-work`](../show-me-your-work/SKILL.md) |
| 设置各角色模型和推理预算 | [`/setup-fedflow`](../setup-fedflow/SKILL.md) |
| 将自己的工作习惯变成个人模式技能 | [`/automate-me`](../automate-me/SKILL.md) |
| 把完成任务获得的经验转成技能修改 | [`/reflect`](../reflect/SKILL.md) |
| 防止智能体在这个仓库重复犯错 | [`/correct`](../correct/SKILL.md) |
| 审计给智能体看的文字，用代码和检查替代可执行规则，再通过盲测消融精简剩余内容 | [`/no-prose`](../no-prose/SKILL.md) |
| 制作通过按钮向 webhook 发请求以唤醒 Grok Bot 的页面 | [`/make-bot-ui`](../make-bot-ui/SKILL.md) |
| 了解 FedFlow 如何使用 | [`/fed-help`](../fed-help/SKILL.md) |

如果同级技能目录中有表格没列出的技能，读取其文件头并按描述选择。`principle-*` 目录见下文。

### 容易混淆的选择

- `/how` 解释代码做什么，`/why` 解释原因，`/teach` 运行其中一个或两个，再用白话讲清。
- `/arena` 把相同要求交给每位执行者，合并最佳部分。`/swarm` 按分片或竞速分派，汇总成一份报告。
- `/interrogate` 审查差异本身。`/blast-radius` 检查差异之外的破坏，验证使改动安全的关键事实。
- `/recall` 跨最近的会话重建上下文。`/ketchup` 只看本会话自用户上一条消息以来的变化。恢复某个指定会话或分支用“接手上次工作”流程。
- `/figure-it-out` 设计一次严谨的执行过程。“无人值守执行”流程推进单个任务直到满足完成条件。
- `/correct` 从智能体反复犯的错误出发，固化修复措施。`/no-prose` 从上到下审计已有文档、规则和技能，删掉盲测消融表明没有价值的文字。

### 不属于 FedFlow 的功能

<!-- fedflow:external -->
- `/deslop`、`control-cli`、`control-ui` 来自 `cursor-team-kit` 插件。
- `/loop` 和 `/create-skill` 是 Cursor 内置功能。
- FedFlow 没有 `/orchestrate` 技能。若斜杠菜单中有它，来源是其他插件。
<!-- /fedflow -->

## 流程和原则

流程是 `/fed-mode` 内部的步骤清单，没有独立斜杠命令。在模式中描述任务就能选中，也可以直接说下列短语。

- “盯着这个 PR”或“看看 PR 123”启动 PR 跟踪，推进到可合并后停止。只有用户要求合并、落地或交付且已明确授权时才实际合并。
- “把这组依赖 PR 按顺序合入”启动交付变更流程。
- “接管这个分支”启动接手上次工作流程。
- “安全暂停”启动同名流程。
- “全自动处理这个队列”启动 Autopilot-full。“自动执行，不要合并”启动 Autopilot-stack。
- “执行评估流程”启动 Eval。

<!-- fedflow:babysit -->
没有 `/fed-mode` 时，“盯着这个 PR”可能触发 Cursor 自己的同类技能。<!-- /fedflow -->[主入口](../fed-mode/SKILL.md) 列出全部流程。[指南第 6 章](../../docs/guide/06-verify-and-ship.md) 说明如何创建、跟踪和合入 PR。

FedFlow 没有独立的规划技能。<!-- fedflow:plan -->可以搭配 Cursor 的计划模式。<!-- /fedflow -->涉及多个阶段或堆叠 PR 时，请 `/fed-mode` 制定计划会运行 [多阶段计划](../fed-mode/playbooks/multi-phase-plan.md)，只写计划，不实施。设计问题先用原型流程或 `/architect` 通过代码解决。

每条原则都是独立的单规则技能，`/fed-mode` 会读取并在回复中引用。用户很少直接调用，可以按名字引导，例如“应用实际结果验收原则，给我看真实输出”。输入 `/principle-<名称>` 也能按需加载。[指南第 8 章](../../docs/guide/08-principles.md) 列出所有原则。

## 纠正跑偏的任务

| 现象 | 处理办法 |
| --- | --- |
| 几轮之后模式失效 | 先前可能只按了 Enter。设为自定义模式，或每项任务以 `/fed-mode` 开头。 |
| 提问被当作上一任务的下一步 | 说“新任务”，或说明这轮不用模式。 |
| 新模型选择没有生效 | `/setup-fedflow` 规则对新会话生效，另开一个会话。 |
| 成本超过预期 | 看上文安装与设置里的成本说明。 |
| 技能没有自动加载 | 默认只有 `/setup-fedflow` 按自然语言自动匹配。其余靠点名、规则指引或 `/fed-mode` 调用。它不会运行所有技能。 |
| 并行智能体相互覆盖 | 每个智能体用独立工作树，或用各自拥有独立机器的云端智能体。 |
| 整夜一直在跑却什么也没完成 | `/loop` 需要有通过或失败结果的验收条件，单给时长不够。见 [指南第 7 章](../../docs/guide/07-overnight.md)。 |
| 只靠构建通过就宣布成功 | 要求展示真实命令、操作流程、存储值或性能剖析。这就是用实际结果验收。 |

跑偏时可用 [提问方法](references/prompting.md) 中的一句话纠偏。[指南第 10 章](../../docs/guide/10-recipes-and-pitfalls.md) 有更多常见失误和可复用提示词。

## 个性化 FedFlow

- [个人工作模式](../automate-me/SKILL.md) 根据用户自己的历史起草个人模式技能，与 `/fed-mode` 并用。
- 会话结束后用 [复盘](../reflect/SKILL.md) 把经验转成用户批准的技能修改。
- `/fed-mode 为<工作流程>写一个技能` 启动编写技能流程。评估流程可以对技能修改做盲测。
- 技能表现不对时，用单独的 PR 修复，避免混入发现问题时正在开发的功能。

[指南第 9 章](../../docs/guide/09-make-it-yours.md) 逐项介绍这些做法。

## 回复

先回答问题。最多给一个代码块示例，有合适场景时从 [提示词示例](references/recipes.md) 改写，再附上文件链接。除非用户要求完整地图，否则保持简短。
