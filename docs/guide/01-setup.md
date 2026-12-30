# 配置 FedFlow

这一章带你安装插件，选择 FedFlow 使用的模型，并运行第一个任务。配置只需要一条命令和一小段对话。

## 安装插件

<!-- fedflow:install -->
在 agent-toolkit 仓库根目录运行以下命令，安装 Codex 和 Claude Code 版本。

```sh
./install.sh --plugin fedflow
```

只用一个客户端时，在命令末尾加 `codex` 或 `claude`。Cursor 使用构建出的 `dist/fedflow/cursor/plugins/fedflow`。上游的安装方式是在 Cursor 对话中运行 `/add-plugin pstack`，然后等 Cursor 确认安装。该命令安装原版，使用中文 Java 版请选本地 FedFlow 插件。

在已登记 agent-toolkit 市场的 Claude Code 中也可运行 `/plugin install fedflow@agent-toolkit`。Claude Code 会给插件命令加前缀，本指南的命令要加 `fedflow:`，例如 `/fedflow:setup-fedflow`。角色规则写入 `~/.claude/rules/fedflow-models.md`，其他差异见 [Claude Code 适配说明](../harness/claude-code.md)。Codex 可直接点名技能，模型选择遵循宿主能力和授权。
<!-- /fedflow -->

## 选择模型

运行下面的命令。

```text
/setup-fedflow
```

<!-- fedflow:budget -->
[配置角色模型](../../skills/setup-fedflow/SKILL.md) 会检测你能使用的模型，询问推理预算，列出代码执行者、判断角色和各评审小组，问你希望怎样选。回答这些问题即可。它会写入 `~/.cursor/rules/fedflow-models.mdc`，这是供 FedFlow 各技能读取的一份简短规则。

上游默认值对应 `large` 预算。代码、文字和判断使用推理强度为 `xhigh` 的 Opus 5.5，评审小组和并行执行者通常使用 `high`，其中 Gemini 4 Neon 席位默认 `xhigh`。所有角色都不超过 `xhigh`。评审小组之外，只有你为该任务明确指定 Fable 5.2，或同一任务说明交给 Opus 5.5 运行两次仍未通过检查时，才使用 Fable 5.2。`medium` 将各角色降低一档，`small` 降低两档，都能减少令牌消耗。实际采用的模型须经检测可用。

只覆盖你在意的角色即可。规则中没有对应行的角色沿用技能默认值。要恢复默认，删除该角色行。重跑 `/setup-fedflow` 时会保留与默认模型不同的定制。若默认值有变化，旧规则仍锁定旧默认值，直到再次配置。重跑会替换能识别的旧默认值，告知替换项，保留其他选择。无法识别的固定值，可先移除对应行，或在确认无需保留其他配置后移除整份规则。
<!-- /fedflow -->

如果你用自动选择，把角色设为 `inherit-parent` 或 `auto`，FedFlow 会省略子智能体的 `model` 字段，使其继承父对话模型。这两个值意思相同，都是别名。面板角色使用列表，每个条目运行一个子智能体，列表长度决定人数。配置还包括 `swarm workers`，为 `/swarm` 的每个执行者指定默认模型，除非竞速任务为各组分别指定模型。

## 是否接受验证技能的建议

配置将结束时，`/setup-fedflow` 在项目里查找能证明应用行为的 `verify-*` 技能或现成工具。如果都没有，会询问一次要不要用 [创建验证技能](../../skills/create-verification-skill/SKILL.md) 生成一个。

接受后，在项目中会写入 `.cursor/skills/verify-<应用>/`。这份项目技能教智能体像用户一样操作应用，交付前会实际验证一次。拒绝则继续配置，你随时可以自己运行 `/create-verification-skill`。详见 [验证与交付](06-verify-and-ship.md)。

刚开始使用 FedFlow 时，建议接受。能自检的智能体可以一直推进到检查通过。做不到自检，就得把每项结果都交给你手工核对。整份指南里，这项投入的回报尤其大。

如果项目还没有形式化验证技能，随后会询问一次是否用 [创建形式化验证技能](../../skills/create-formal-verification-skill/SKILL.md) 生成。测试检查人想到并写下的用例，形式化验证则检查给定范围内的所有情况是否满足一个关键性质，例如“同一任务绝不会同时运行两次”。如果代码有并发、重试、状态机或解析器，缺陷代价高而测试又难以触及出错的情形，建议接受。否则可以拒绝，等情况变化后再运行。详见 [验证与交付](06-verify-and-ship.md)。

如果保存了规则，开启新会话确认配置生效。

## 控制成本

子智能体和评审小组会额外消耗令牌。想减少开销，可以这样做。

- 重跑 `/setup-fedflow`，选择较小的推理预算或更便宜的模型。主对话用强模型，写代码的角色用便宜且快的模型，是一种实用分工。
- 把角色设为 `auto` 或 `inherit-parent`，让它使用当前对话模型。
- 缩短面板列表，每个条目都会运行一个子智能体。
- 将完整的 `/fed-mode` 流程留给需要严谨验证的工作。显而易见的小修改可以精简步骤。

## 运行第一个任务

选一个真实的小任务，像和同事说话一样描述它。

```text
/fed-mode 为这个命令增加 --json 选项。原有文本输出逐字节不变。两种形式都要验证。
```

观察待办列表。前几项就是从匹配到的流程里复制过来的步骤。这个例子匹配新增功能流程。

<!-- fedflow:persistence -->
之后可以正常跟进。要在 Cursor 中整段对话都启用 `/fed-mode`，从 `/` 菜单选择它时，Mac 用 Option+Enter，Windows 用 Alt+Enter。这样会启动 [自定义模式](https://cursor.com/docs/skills#using-a-skill-as-a-custom-mode)，在你退出前每一轮都留在上下文中。Agents 窗口和 CLI 支持自定义模式。只按 Enter 会把技能附到一条消息，对话继续后影响逐渐减弱。Codex 和 Claude Code 也可以通过全局开发规则默认进入流程。
<!-- /fedflow -->

下一章读 [用 fed-mode 分派任务](02-fed-mode.md)。
