# pstack 原作者介绍与 FedFlow 使用说明

本页译自 Lauren Tan（Poteto）的 [pstack 0.15.51 原始 README](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/README.md)。开篇保留作者的第一人称。后面的命令、目录和开发规范按 FedFlow 的命名、Java 适配与本地构建方式调整。原作者的个人经历与观点仅指上游项目。

## 原作者的话

我是 [Poteto](https://x.com/poteto)。我没当过总裁或 CEO，但在 Meta、Netflix 和 Cursor 处理过数百万行代码。我也是 React 核心团队的一员，参与开发和维护 React Compiler。

越来越多人觉得 AI 写出了太多粗制滥造的代码。我也这么想。我可不想交付的东西像是二十个糊弄差事的人一起赶出来的。光追求产量却不讲质量，没什么值得向往。想快，先把问题钻透。

**pstack 是我给出的答案。** 这套技能就是我每天在 Cursor 用来交付高质量代码的工具。它让 Cursor 像一支真正的工程团队那样工作。我希望写出的代码更少，质量更高。

**pstack 让你敢于并行。** 当你能让一个智能体深入解决问题，相信它会写出可靠、可验证的代码，你就能放心地并行工作。用 `poteto-mode` 同时启动多个智能体，相信它们都会遵守严谨的工程原则。

**Cursor 让你发挥不同模型的长处。** 每个前沿模型都有自己的优点和局限。你可以搭配任意模型使用 pstack。事实上，我的许多技能都会让多个模型协作，发挥各自独特的优势。

欢迎派生自己的版本，改进它，让它适合你。也欢迎提交 PR！

## 安装 FedFlow

按[仓库安装说明](../README.md)安装和更新本地插件。原版通过 Cursor 插件目录或 Claude Code 的 `cursor/plugins` 市场分发。在这个仓库中，请从根目录运行下列命令，指定 FedFlow。

```sh
./install.sh --plugin fedflow
./status.sh
```

命令默认安装到 Codex 和 Claude Code。使用 Cursor 时请按[插件说明](../bundles/fedflow/README.md)载入构建结果。Claude Code 的第三方市场可能不会自动更新，已安装的版本可能保持不变。对于上游远程市场，作者建议在 `/plugin` 的市场页选择对应市场并启用自动更新，也可用 `claude plugin update` 手动更新。对本地 FedFlow 运行 `./update.sh --plugin fedflow` 从当前工作树更新。

Claude Code 为插件命令和智能体加前缀，例如 `/fed-mode` 写作 `/fedflow:fed-mode`。其他名称见 [Claude Code 适配说明](./harness/claude-code.md)。使用 `/fedflow:setup-fedflow` 配置角色模型。遇到 Bugbot 或 Cursor 自动化等专属功能，若没有等效能力就跳过并用一行说明。

上游 Claude Code 安装的是仓库根目录 [`harness/pstack/`](https://github.com/cursor/plugins/tree/main/harness/pstack) 下的生成副本，包含 README 和指南。上游修改后要运行 `node scripts/generate-pstack-harness-trees.mjs` 并提交结果，否则 CI 会因副本过期失败。FedFlow 使用本仓库的 `python3 bundles/fedflow/build.py` 构建三端产物，直接编辑公共源码，不手改构建结果。

## 开始使用

只需两步。

1. 运行 [`/setup-fedflow`](../skills/setup-fedflow/SKILL.md)，选择推理预算和希望使用的模型。
2. 遇到需要严谨处理的工作，使用 [`/fed-mode`](../skills/fed-mode/SKILL.md)。

第一次使用可以跟着[入门指南](./guide/README.md)做一项真实任务，从配置、写提示，一直到验证与隔夜运行。卡住或不确定选哪个技能时，就问 [`/fed-help`](../skills/fed-help/SKILL.md)。

其他技能按场景使用，主模式会在需要时调用。上游默认把编码任务（功能、重构、缺陷、性能和持续优化）、文案和判断交给 Opus 5.5 的 xhigh 档，没有角色高于 xhigh。评审组之外，只有用户点名或 Opus 5.5 连续两次对同一份任务说明执行失败时，才启用 Fable 5.2。默认评审组为 Fable 5.2、Opus 5.5、Gemini 4 Neon。用 [`/setup-fedflow`](../skills/setup-fedflow/SKILL.md) 修改，实际可选范围取决于宿主和授权。

## 使用主模式

在任务开始时使用 [`/fed-mode`](../skills/fed-mode/SKILL.md)。它会读请求、选择流程，按步骤需要加载其他技能。在 Cursor 中，先从 `/` 菜单选中 `/fed-mode` 再输入任务，这样技能就会附到这条消息上。

这是处理严谨工程任务的主要快捷入口，自带 22 套流程。

```text
/fed-mode 这个 PR 有个隐蔽的缺陷。即使闲置，滚动位置也会每 750 毫秒漂移一次。先复现，再修复并验证。
```

```text
/fed-mode 我要睡了。把这一组 PR 依次合入，遇到偶发 CI 失败也要跟进。我希望早晨前全部合并。
```

| 流程 | 适用情形 |
| --- | --- |
| [问题调查](../skills/fed-mode/playbooks/investigation.md) | 只读提问，例如某模块怎么工作、为何这样设计、结论是否可靠。 |
| [缺陷修复](../skills/fed-mode/playbooks/bug-fix.md) | 复现缺陷、找出根因，依据运行时证据修复。 |
| [性能问题](../skills/fed-mode/playbooks/perf-issue.md) | 追踪已经测出的缓慢路径，相对基线改进。 |
| [持续优化](../skills/fed-mode/playbooks/hillclimb.md) | 持续改善一项指标，循环验证假设，比较前后实测结果，每项采纳的改善单独提交。 |
| [运行时取证](../skills/fed-mode/playbooks/runtime-forensics.md) | 通过插桩诊断泄漏、空闲时 CPU 空转、画面异常等在线症状。 |
| [追踪文件取证](../skills/fed-mode/playbooks/trace-forensics.md) | 解读已采集的 CPU 剖析、追踪、spindump 或堆快照。 |
| [新增功能](../skills/fed-mode/playbooks/feature.md) | 从明确命名的数据模型出发，增加或改变行为。 |
| [重构](../skills/fed-mode/playbooks/refactoring.md) | 调整结构或形态，保持行为不变。 |
| [快速原型](../skills/fed-mode/playbooks/prototype.md) | 用一次性草图低成本做设计或行为决策，靠观察回答实证问题。 |
| [视觉一致性](../skills/fed-mode/playbooks/visual-parity.md) | 确保两套 UI 实现逐像素一致。 |
| [编写技能](../skills/fed-mode/playbooks/authoring-a-skill.md) | 编写或编辑 `SKILL.md`。 |
| [对照评估](../skills/fed-mode/playbooks/eval.md) | 通过盲测检验技能或提示变更怎样影响智能体行为。 |
| [跟踪合并请求](../skills/fed-mode/playbooks/babysit.md) | 跟进冲突、评审讨论和 CI，让单个或一组 PR 达到可合并状态。 |
| [交付变更](../skills/fed-mode/playbooks/shipping.md) | 独立验收全绿的分支栈，从底向上合入连续通过的一段。默认 GitHub，Origin 可用时用 Origin。 |
| [无人值守执行](../skills/fed-mode/playbooks/autonomous-run.md) | 持续推进长任务直至达标。 |
| [按队列自动推进交付](../skills/fed-mode/playbooks/autopilot-full.md) | 每个独立 PR 一名负责人跟进到合并。就绪时由一组独立执行者验证，后续补丁有变化就复查。 |
| [验证依赖分支](../skills/fed-mode/playbooks/autopilot-stack.md) | 执行到验证完成，交给用户评审和合入。只有存在实际依赖才叠放 PR。 |
| [接手上次工作](../skills/fed-mode/playbooks/session-pickup.md) | 恢复工作或接手其他智能体未完成的任务。 |
| [安全暂停](../skills/fed-mode/playbooks/pause-safely.md) | 干净地暂停进行中的工作，便于日后恢复。 |
| [多阶段计划](../skills/fed-mode/playbooks/multi-phase-plan.md) | 规划跨阶段或有依赖关系的多个 PR。 |
| [清理工作树](../skills/fed-mode/playbooks/worktree-cleanup.md) | 通过安全检查后，清理已合并或废弃的工作树及过期的 iOS 模拟器，回收磁盘空间。 |
| [创建合并请求](../skills/fed-mode/playbooks/opening-a-pr.md) | 从有序小提交创建可评审的 PR，使用约定式提交标题和简报式正文。其他交付流程在结尾调用。 |

主模式启动后有三个动作。

1. 匹配[工作流程](../skills/fed-mode/SKILL.md)，把流程步骤原样复制到待办清单开头。
2. 当某个步骤的触发条件满足时，转交相应技能。
3. 从使用者和维护者的角度组织回复，去掉空话。

完整规则见 [`skills/fed-mode/SKILL.md`](../skills/fed-mode/SKILL.md)。

要让 `/fed-mode` 在 Cursor 中跨轮次生效，从 `/` 菜单选中后，按 Mac 的 Option+Enter 或 Windows 的 Alt+Enter。这样就会进入 Cursor 在 Agents 窗口和 CLI 中提供的[自定义模式](https://cursor.com/docs/skills#using-a-skill-as-a-custom-mode)。退出之前，每轮上下文都保留该模式。普通 Enter 只附加到当前消息。

`/fed-mode` 还可以配合 Cursor 内置的 `/loop` 命令，让工作持续很多小时，同时保持严谨的检查。

## 直接调用技能

多数时候 `/fed-mode` 会在步骤需要时自行调用 `why`、`architect`、`arena`、`swarm`、`interrogate`、`unslop`、`no-comments`、`technical-writing`、`tdd` 和工程原则。也可以直接提出下列请求。

```text
/how 我们怎样取消运行？逐个查询要取消的运行时，会出现 N+1 问题吗？
/interrogate 评审这个 PR。
```

[完整技能索引](../skills/fed-help/SKILL.md)按使用场景列出各项技能、调用方式与提示。原版 `poteto-mode`、`poteto-help`、`setup-pstack` 在此分别为 `fed-mode`、`fed-help`、`setup-fedflow`。原版 TypeScript 工程规范已映射到 [Java 开发规范](../skills/java-best-practices/SKILL.md)。

| 技能 | 何时使用 |
| --- | --- |
| [`/fed-mode`](../skills/fed-mode/SKILL.md) | 处理任何有一定复杂度任务的默认入口。 |
| [`/fed-help`](../skills/fed-help/SKILL.md) | 刚开始使用或不清楚选哪个技能、流程或原则时，先弄清意图，再针对这一部分回答并给出可直接输入的提示。仅在点名时运行。 |
| [`/in-your-own-words`](../skills/in-your-own-words/SKILL.md) | 想让智能体在开始前复述目标和问题。仅在点名时运行。 |
| [`/sharpen`](../skills/sharpen/SKILL.md) | 发送提示前加深专业程度，保持范围不变。补入顶尖专业人士会主动做的事、起步所需的原始材料、方法、工具和外部核验。只交还改写后的提示，其中要求智能体用原型决定能实测的选择，产品和偏好交给你。仅在点名时运行。 |
| [`/reframe`](../skills/reframe/SKILL.md) | 想做的东西叫不出名字，很难向智能体说清。先读你的文件和原话。若描述有多种解释，列出两三个候选问题及区分信号，选出最可能的一个。给出 8 到 12 个专家术语，按对实现的影响排序。每个对应原描述中的具体部分和一个链接已核验的真实项目。再借用两三个解决过同类问题的相邻领域的术语，说明各个类比在哪里失效，最后用这些词改写描述。仅在点名时运行。 |
| [`/how`](../skills/how/SKILL.md) | 想逐步理解某个子系统怎样工作。 |
| [`/why`](../skills/why/SKILL.md) | 想知道为何这样设计。追溯引入设计和每次后续改动的提交与 PR 讨论，线索不足再查其他来源。引用作者记录，标明自己的推断和记录没回答的问题。 |
| [`/recall`](../skills/recall/SKILL.md) | 开始或恢复任务时，用个人会话历史和共享记录重建近期相关上下文，交回简短的现状简报。 |
| [`/ketchup`](../skills/ketchup/SKILL.md) | 用白话和小图讲清本会话自你上一条消息以来的变化。即便篇幅变长，也要列全待决事项，让你仅看回复就能做决定。 |
| [`/ketchup-video`](../skills/ketchup-video/SKILL.md) | 把进度回顾做成带字幕的短幻灯视频，在视频下方用文字列出待决事项。 |
| [`/blast-radius`](../skills/blast-radius/SKILL.md) | 看似很小的改动可能破坏其他地方时，找出保证安全的关键事实，运行代码予以证明。 |
| [`/architect`](../skills/architect/SKILL.md) | 即将跨函数边界编码前，先确定调用方用法、类型和模块结构。 |
| [`/arena`](../skills/arena/SKILL.md) | 同一件事并行尝试 N 次，再吸收各方案的最佳部分。 |
| [`/swarm`](../skills/swarm/SKILL.md) | 让 N 名执行者并行分片工作或竞速，最后汇总成一份报告。 |
| [`/interrogate`](../skills/interrogate/SKILL.md) | 用不同模型尝试推翻当前差异，只保留实际运行能够证实的问题。 |
| [`/automate-me`](../skills/automate-me/SKILL.md) | 按你的真实工作方式起草自己的 `-mode` 技能。 |
| [`/make-bot-ui`](../skills/make-bot-ui/SKILL.md) | 构建页面或仪表盘，按按钮通过 webhook 唤醒 Grok Bot，包含发送端密钥交接和 Tailscale 配置。 |
| [`/setup-fedflow`](../skills/setup-fedflow/SKILL.md) | 为每个角色选模型。检测可用模型并写入配置规则。 |
| [`/reflect`](../skills/reflect/SKILL.md) | 一项耗时任务已经交付，将方法沉淀为技能修改。 |
| [`/correct`](../skills/correct/SKILL.md) | 不断纠正智能体重复犯的错误时，挖掘历史、归纳错误类型，在能有效解决的最高层处理。先架构，再类型、静态检查和 CI，其后是测试，文档放最后。保留每条规则与强制执行机制的对应表。 |
| [`/no-prose`](../skills/no-prose/SKILL.md) | 精简面向智能体的 Markdown。清点文档、规则和技能，把能强制执行的说法移到代码、类型、静态检查或测试。删除失效文字，剩余文字若未通过盲法消融试验也删掉。 |
| [`/teach`](../skills/teach/SKILL.md) | 想真正理解变更或子系统时，结合 how 和 why，用一幅幅图逐步组织成通俗解释。 |
| [`/tdd`](../skills/tdd/SKILL.md) | 修复缺陷且本地测试成本低时，先写失败测试再修复。 |
| [`/benchmark-checklist`](../skills/benchmark-checklist/SKILL.md) | 已运行基准测试或测出提速、回归时，先查瓶颈、调优、错误、复测和端到端意义，再报告或采取行动。 |
| [`/no-comments`](../skills/no-comments/SKILL.md) | 评审前清理注释。启动注释狂人，处理采纳的发现，为声称的约束提出可强制执行的表达方式。 |
| [`/java-best-practices`](../skills/java-best-practices/SKILL.md) | 阅读或编辑 Java 时，将类型系统原则落实到具体语法。 |
| [`/figure-it-out`](../skills/figure-it-out/SKILL.md) | 没有现成流程适合时，为当前任务设计严谨、可审计的流程。 |
| [`/show-me-your-work`](../skills/show-me-your-work/SKILL.md) | 需要能复核的决策记录时，将决定写到可提交的 TSV。 |
| [`/create-verification-skill`](../skills/create-verification-skill/SKILL.md) | 项目缺少能以脚本证明应用行为的工具时，生成项目本地验证技能和功能地图，支持不同语言和平台。 |
| [`/maintain-verification-skill`](../skills/maintain-verification-skill/SKILL.md) | 功能地图已经偏离应用时，先并行读源码，再实际运行一遍。至多创建一个只含已证实修正的 PR。 |
| [`/create-formal-verification-skill`](../skills/create-formal-verification-skill/SKILL.md) | 普通测试难以覆盖竞态、重试、状态机、解析器或不安全代码的失效场景时，用匹配的工具验证一项性质，并生成项目本地技能，方便每次变更复查。 |
| [`/maintain-formal-verification-skill`](../skills/maintain-formal-verification-skill/SKILL.md) | 形式化验证覆盖的代码在上次检查后已变化时，更新模型、工具或性质以匹配代码。重新运行并说明每项失败来自验证漂移还是代码缺陷。 |
| [`/statechart`](../skills/statechart/SKILL.md) | 负责行为或证明的人需要直观理解时，检查 TLA+ 模型或 Lean 4 证明，用 Mermaid 绘图，标出每条违规或未证缺口，给出抵达各处的最短路径。 |
| [`/unslop`](../skills/unslop/SKILL.md) | 清理文字，去掉明显的 AI 写作痕迹。 |
| [`/bro`](../skills/bro/SKILL.md) | 用普通人能懂的语言复述上一条消息，避免行话。 |
| [`/technical-writing`](../skills/technical-writing/SKILL.md) | 按 Diátaxis、Google 开发者写作风格、简化技术英语和全球英语等分层标准撰写文档、RFC、README、PR 描述和提交消息。 |

## 提示示例

原作者多数时候以主模式开头，由它选择流程。以下示例同时展示直接调用其他技能的方法。

```text
缺陷修复      /fed-mode 这个 PR 即使闲置也每 750 毫秒出现一次滚动漂移。先复现，再修复并验证。
性能分析      /fed-mode 大列表已经虚拟化，加载仍要一两秒。采集 CPU 追踪并说明原因。
新增功能      /fed-mode 在功能开关后实现一个小功能。验证它确实可用。
快速原型      /fed-mode 为 Markdown 渲染器搭两个原型方便对比，每个原型启动一个智能体。
多阶段计划    /fed-mode 将这批技能作为插件开源。不要泄漏内部内容，在临时目录工作，先给我看依赖图。
隔夜运行      /fed-mode 我要睡了。把这一组 PR 依次合入，CI 偶发失败也要跟进，早晨前全部合并。
跟踪 PR       /fed-mode 看一下 PR 123，还有什么未处理？
视觉一致性    /fed-mode 开启此开关时行间距过大。第二张图才正确。复现并修到一致。
专项执行      /fed-mode 我要离开一阵。把同步存储的所有调用方迁到新的异步存储，保持行为不变。我要回来时能确信迁移正确。
运行机制      /how 如何取消运行？逐个查询待取消的运行时会有 N+1 问题吗？
设计动机      /why 为什么这个功能开关还没打开？
架构设计      设计高信噪比、无误报的插桩方案。先用 /architect 设计。
多方案比较    /arena 把我的提示原样交给参赛者。我要对比他们的提案和你的。
并行检查      /swarm 检查 packages/ 下的每个包，分别运行自己的 check.sh。每包一名执行者，汇总为一份报告。
质询评审      /interrogate 评审这个 PR。
测试驱动      /tdd 实现它。
精简表达      能用 /unslop 清理并精简新增内容吗？
复盘          /reflect 这次花太久了。记录经验，让下次别再走弯路。
纠偏          /correct
精简规则      /no-prose
决策记录      /show-me-your-work 留下决策记录，方便我回来审计。
定制工作流    /automate-me
帮助          /fed-help 评审这个分支应该用哪个技能？
```

## fed-agent 和注释狂人

收到 [`/fed-mode`](../skills/fed-mode/SKILL.md) 的会话亲自执行流程，负责待办清单和每一次子智能体调度。

[`subagent_type: "fed-agent"`](../agents/fed-agent.md) 是流程中受委派执行者的角色。开始工作前，它会通读 `fed-mode`，包括内嵌的原则索引。直接换成 `generalPurpose` 会跳过这一步，容易偏离规则。不要再启动一个 `fed-agent` 来主持主流程。主模式和受委派的角色遵循同一套执行约定。

[注释狂人](../agents/comment-sicko.md)是专门审查注释的角色，支持自定义角色的宿主可用 `subagent_type: "comment-sicko"`。默认只读评审，通常通过 [`/no-comments`](../skills/no-comments/SKILL.md) 调用。Codex 通过对应技能附带的角色说明传递职责。

## 工程原则

每条原则单独写成短技能，共 24 条。`fed-mode` 内嵌索引，在任务开始时读取。独立文件方便其他技能按名称引用，也让索引能指向完整规则。按核心方法、架构、验证、委派和经验沉淀分组的[原则索引](../skills/fed-mode/SKILL.md)给出各项触发条件和全文链接。[用原则名称指导工作](./guide/08-principles.md)提供使用实例。

| 原则 | 分组 | 规则 |
| --- | --- | --- |
| [laziness-protocol](../skills/principle-laziness-protocol/SKILL.md) | 核心 | 优先删除，用能解决问题的最小改动。 |
| [foundational-thinking](../skills/principle-foundational-thinking/SKILL.md) | 核心 | 写逻辑前选核心类型和数据结构，排定基础骨架与功能的先后，弄清并发参与者共享什么。数据结构选对，后续代码就会自然清楚。 |
| [redesign-from-first-principles](../skills/principle-redesign-from-first-principles/SKILL.md) | 核心 | 假设新需求从第一天就是基本前提，重新设计，避免事后硬拼。 |
| [attack-the-premise](../skills/principle-attack-the-premise/SKILL.md) | 核心 | 同一前提下两次以上修复都过不了同一检查时，写下并直接检验前提，再决定是否继续据此修复。 |
| [subtract-before-you-add](../skills/principle-subtract-before-you-add/SKILL.md) | 核心 | 先移除死负担、重复校验和残余的占位引用，再在简化后的基础上扩展。 |
| [minimize-reader-load](../skills/principle-minimize-reader-load/SKILL.md) | 核心 | 数清从问题到答案隔了多少层、读者脑中要记多少隐藏状态。折叠单调用者包装，缩小可变状态范围。 |
| [outcome-oriented-execution](../skills/principle-outcome-oriented-execution/SKILL.md) | 核心 | 有明确阶段边界的重写和迁移应朝目标架构收敛，避免用一次性兼容代码维持过渡状态的表面平滑。 |
| [experience-first](../skills/principle-experience-first/SKILL.md) | 核心 | 优先用户体验，即使实现不方便。宁可少交付几个打磨好的功能，也别堆砌粗糙功能。 |
| [exhaust-the-design-space](../skills/principle-exhaust-the-design-space/SKILL.md) | 核心 | 做两三个竞争原型，并排比较后再决定。 |
| [build-the-lever](../skills/principle-build-the-lever/SKILL.md) | 核心 | 不只批量工作，任何有一定复杂度的编辑、迁移、分析和检查都可先造工具。用自动改写程序、脚本、生成器或子智能体遵循的技能执行或举证，留给评审者重跑。 |
| [model-the-domain](../skills/principle-model-the-domain/SKILL.md) | 架构 | 用结构表达领域规则，避免条件散落各处。 |
| [boundary-discipline](../skills/principle-boundary-discipline/SKILL.md) | 架构 | 把防护集中在 CLI、配置、网络和外部 API 等系统边界。内部信赖类型，用纯函数承载业务逻辑。 |
| [type-system-discipline](../skills/principle-type-system-discipline/SKILL.md) | 架构 | 让非法状态无法表达，用独立类型区分有业务语义的基础值，在边界解析外部数据，穷尽变体，从权威结构定义推导类型。 |
| [make-operations-idempotent](../skills/principle-make-operations-idempotent/SKILL.md) | 架构 | 无论上次执行到哪一步，都能收敛到相同终态。 |
| [migrate-callers-then-delete-legacy-apis](../skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) | 架构 | 同一批迁移调用者并删除旧 API，不保留兼容层。 |
| [separate-before-serializing-shared-state](../skills/principle-separate-before-serializing-shared-state/SKILL.md) | 架构 | 先消除共享，只有必须保证唯一写入者时才从结构上强制串行。 |
| [prove-it-works](../skills/principle-prove-it-works/SKILL.md) | 验证 | 任务结束、宣布完成之前运行真实功能、读回实际值、检查差异。间接指标、自述或编译成功都无法替代真实产物。 |
| [fix-root-causes](../skills/principle-fix-root-causes/SKILL.md) | 验证 | 把每个症状追到系统首次出错之处，在那里修复。只有被防护的状态本身合法时，添加防护才算修复。 |
| [sequence-verifiable-units](../skills/principle-sequence-verifiable-units/SKILL.md) | 验证 | 批量检查、迁移、连续同类编辑、提交或 PR 叠放都要拆成各自可验收的小单元。逐个核实再继续，按方便评审者验证的顺序交付。 |
| [test-behavior-not-implementation](../skills/principle-test-behavior-not-implementation/SKILL.md) | 验证 | 写、改或保留测试时，断言代码使用者能观察到的结果。行为破坏时测试应失败，只有内部变化时仍应通过。 |
| [explain-the-number](../skills/principle-explain-the-number/SKILL.md) | 验证 | 采信、报告提速、回归、吞吐、延迟或评估结果，或据此行动之前，查清瓶颈，排除测到其他工作的可能。 |
| [guard-the-context-window](../skills/principle-guard-the-context-window/SKILL.md) | 委派 | 大量资料交给子智能体，主会话只保留摘要。 |
| [never-block-on-the-human](../skills/principle-never-block-on-the-human/SKILL.md) | 委派 | 可逆且已获授权的工作先做并展示结果，用户可随后纠偏。不可逆操作先确认。 |
| [encode-lessons-in-structure](../skills/principle-encode-lessons-in-structure/SKILL.md) | 经验沉淀 | 将规则写入静态检查、元数据标记、运行时检查或脚本，避免反复追加文字。 |

## 需要另行提供的能力

主模式引用的某些能力并未随插件分发。

- `/deslop` 命令和 `deslop` 技能来自 `cursor-team-kit` 插件。
- 操作 CLI、TUI 的 `control-cli` 和操作浏览器、Electron、网页的 `control-ui` 也来自 `cursor-team-kit`。
- `/create-skill` 是 Cursor 内置命令。Cursor 还内置了跟踪 PR 的 `/autopilot`。在 `fed-mode` 中，PR 状态请求走[跟踪合并请求流程](../skills/fed-mode/playbooks/babysit.md)。

Cursor 用户需要上述整套外部能力时，可以搭配 `cursor-team-kit`。其他客户端按可用工具选择等效方式。

## 为什么没有单独的规划技能

原作者认为 Cursor 自带的计划模式与 pstack 配合得很好。他个人不偏好先做计划，认为代码就是最好的规格。如果你确实需要计划，[`/fed-mode`](../skills/fed-mode/SKILL.md) 也提供规划流程，只是不会对每个任务默认启用。

## 改成自己的工作方式

原版 `poteto-mode` 体现了作者的个人风格，未必完全适合你。

输入 [`/automate-me`](../skills/automate-me/SKILL.md)。它会从允许读取的近期会话中提取你的实际工作方式，起草 `<你的名字>-mode` 技能，底层继续调用 FedFlow。这样既保留了现有基础，又能在 `fed-mode` 旁边使用自己的调度技能。

模型也可以配置。输入 [`/setup-fedflow`](../skills/setup-fedflow/SKILL.md)。它会检测你有权使用的模型，在宿主支持时写入一条始终生效的简短规则，分别指定编码、判断和评审组的模型。每个相关技能都会读取规则，缺失时回退到默认值，所以只需覆盖想改的部分。

默认值发生变化后，旧规则仍会固定原有默认值，直到重新运行 `/setup-fedflow`。重跑时会替换能识别的旧默认项，保留其他偏离默认值的角色配置。若有不再需要且无法识别的固定项，请先删除对应角色行或旧规则文件。

## 自动化

上游还提供了一套默认停用的 [Benny 自动化包](../automations/benny/README.md)。Benny 负责分诊 Slack 问题报告，再用真实 UI 证据复现和修复已确认的缺陷。包内文件不注册为斜杠技能。

配置时，让 Cursor 阅读 [`FOR_AGENTS.md`](../automations/benny/FOR_AGENTS.md)。配置流程会把包复制到目标仓库的 `.cursor/automations/benny/`，启用共享技能，将用户配置保存在复制的文件包之外。Benny 依赖 Cursor Automations，只适用于 Cursor。

## 许可证

[MIT](../bundles/fedflow/LICENSE)
