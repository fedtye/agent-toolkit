---
name: setup-fedflow
description: 使用 /setup-fedflow、要求配置 FedFlow 模型、推理预算或更换角色模型时使用。检测可用模型，确认预算与各角色配置，按授权保存偏好。
---

# 配置角色模型

<!-- fedflow:model-setup -->
在 Cursor 中将 FedFlow 各角色使用的模型写入始终应用的 `~/.cursor/rules/fedflow-models.mdc`。宿主不允许指定模型时继承当前模型，说明哪些设置无法生效。写入前确认目标和授权。

## 第一步　检测可用模型

列出本会话能传给 `Task` 子智能体的模型标识，这是可靠来源。如果 Cursor 还提供可列出用户有权使用的全部模型的 API 或命令行工具，优先用它补齐。一个都检测不到时，请用户粘贴可用标识。任何未确认可用的真实模型标识都不得写入。`inherit-parent` 和 `auto` 是别名，即使检测结果里没有也始终有效。

## 第二步　加载当前状态

第五步的规则样例给出默认映射。若 `~/.cursor/rules/fedflow-models.mdc` 已存在，读取 `# budget` 行和各角色值作为当前选择。否则从默认值开始。未在第五步列出的历史角色已经停用，如 `hardest tasks`、`architect runners`、`reflect tooling` 和 `why investigators`，从候选配置中移除。

旧版面板席位最初使用另一种 Gemini，随后改用 `gemini-4-neon-high`。任一版本的面板角色（`arena runners`、`arena cross-judge pool`、`interrogate reviewers`）中，`gemini-4-neon-high` 以及不匹配 `gemini-4-neon-*` 的 `gemini-4-*` 都属于旧默认值，迁移为 `gemini-4-neon-xhigh`。其他档位的 Gemini 4 Neon 视为用户选择，保留。告知用户替换了哪些条目。

没有 `# defaults: 3` 的规则来自较旧的配置流程。旧流程会为所有角色写一行，其中一些值只是旧默认值。进入第三步之前做下列替换。

- 若 `arena cross-judge pool` 恰好由一个 `claude-fable-*`、一个 `claude-opus-*` 和一个 `gemini-*` 构成，无论顺序如何，都替换为第五步的默认列表。Fable 与 Opus 同属一家供应商，Fable 能担任裁判的场景 Opus 也能。
- 将 `# budget: unlimited` 改为 `large`，所有角色上限都是 `xhigh`。
- 如果连 `# defaults: 2` 也没有，把匹配 `grok-*` 的标识视为旧标识。`feature, refactoring`、`bug-fix`、`perf-issue`、`hillclimb` 或 `swarm workers` 中的旧标识改为对应的第五步默认值。三个面板角色中，恰好由一个 `claude-opus-*` 和一个旧标识构成的列表，无论顺序如何，都换成第五步对应列表。其他列表中，每个旧标识改为 `claude-opus-5-5-high-fast`。

其余值都视为用户选择并保留，包括其他角色中的单个旧标识，以及所有 `inherit-parent`、`auto`。列出发生替换的值。

## 第三步　选择预算、映射并确认

### 选择预算

优先用 `AskQuestion` 或宿主的选项界面。若已有预算，指出当前档位。没有规则时说明 `large` 与技能默认值一致。提供以下三档，保留预算键和推理档位。

- `large`　超高推理强度（`xhigh`）
- `medium`　高推理强度（`high`）
- `small`　中等推理强度（`medium`）

### 应用预算

从技能默认值建立工作表。再次运行时保留此前对模型家族、列表或别名的定制。家族按 [候选比较](../arena/SKILL.md) 阶段 A 划分，Fable 单独算一个家族。

以角色的默认推理档位为起点，在 `xhigh > high > medium > low` 上移动。`large` 保持，`medium` 降一档，`small` 降两档。不能超过 `xhigh`，到达 `low` 后不再降。预算标签说明大多数默认处于 `xhigh` 的角色会落在哪一档。

把各角色内真实模型标识的推理强度部分改到对应目标，面板成员也要处理。强度在末段，有 `fast` 后缀时在倒数第二段。如果目标标识不在检测结果中，选同家族已检测到、强度不高于目标的最高一档。没有可选值就标记为待选。两个别名保持不变。

| 默认模型 | medium | small |
| --- | --- | --- |
| `claude-opus-5-5-xhigh-fast` | `claude-opus-5-5-high-fast` | `claude-opus-5-5-medium-fast` |
| `claude-opus-5-5-high-fast` | `claude-opus-5-5-medium-fast` | `claude-opus-5-5-low-fast` |
| `gemini-4-neon-xhigh` | `gemini-4-neon-high` | `gemini-4-neon-medium` |

Opus 5.5 始终用 `-fast` 后缀。Fable 5.2 和 Gemini 没有快速版本，不得拼出这种标识。Gemini 4 Neon 的范围为 `low` 到 `xhigh`，没有 `max` 或 `fast`。面板中的这个席位单独以最高档 `gemini-4-neon-xhigh` 为起点应用预算，`large` 保持原值。

### 展示并确认

列出所有角色和各自的模型，将检测集合之外的真实标识标成待选。逐行列出第二步移除的项目。优先用选择界面询问是接受现状还是修改特定角色。选项仅包含检测到的 `xhigh` 及以下模型和 `inherit-parent`、`auto`。两个别名都让角色跟随父对话模型，使用自动选择的用户可以继续保持自动。

- `arena runners` 和 `interrogate reviewers` 的值是列表，每项启动一个子智能体，别名也计数，列表长度决定并行数量。实际委派须满足宿主和授权条件。
- `arena cross-judge pool` 也是列表，但只选一名裁判。按偏好排列，依次尝试与父模型供应商不同的条目。Fable 和其他 Claude 模型来自同一家供应商。两个别名都不能担任裁判。
- `swarm workers` 为所有执行者提供默认模型，除非竞速或对照实验为各组另行指定。

## 第四步　校验

每个将写入的真实标识都要在已检测集合中，且不超过 `xhigh`。两个别名始终通过。用户所选的真实标识不可用时，暂停写入并重新询问。

## 第五步　写入规则

将以下格式写入 `~/.cursor/rules/fedflow-models.mdc`。使用 `alwaysApply: true`、`# defaults: 3`、包含所选预算和推理档位的 `# budget` 行，角色标签与 `fed-mode` 一致，每个角色占一行。完整重写经确认的专用规则以确保幂等，不覆盖无关内容。下方是上游默认映射示例，实际写入以第四步为准。

```
---
description: FedFlow 各角色的模型选择，覆盖技能默认值
alwaysApply: true
---
# 每个角色一行。删除对应行即可回退到技能默认值。
# inherit-parent 或 auto 表示跟随父对话，省略 Task 的 model 并启动 generalPurpose。面板列表中的别名也计入并行数量。
# defaults: 3
# budget: large (xhigh)
feature, refactoring: claude-opus-5-5-xhigh-fast
bug-fix: claude-opus-5-5-xhigh-fast
perf-issue: claude-opus-5-5-xhigh-fast
hillclimb: claude-opus-5-5-xhigh-fast
judgment and prose: claude-opus-5-5-xhigh-fast
arena runners: claude-fable-5-2-high, claude-opus-5-5-high-fast, gemini-4-neon-xhigh
arena cross-judge pool: claude-opus-5-5-high-fast, gemini-4-neon-xhigh
swarm workers: claude-opus-5-5-high-fast
interrogate reviewers: claude-fable-5-2-high, claude-opus-5-5-high-fast, gemini-4-neon-xhigh
```
<!-- /fedflow -->

## 第六步　确认结果

回读检查，告知用户规则已写入、新会话生效，再次运行此技能即可更新。若宿主只能提供配置建议，明确说明未写入及原因。

## 第七步　可选的验证技能

检查项目有没有能实际操作应用并取得证据的 `verify-*` 技能或现成测试工具。如果没有，只询问一次。

> 要为项目创建一个本地验证技能吗？它让智能体像用户一样操作应用，证明改动有效。我可以用 `/create-verification-skill` 生成。

同意时调用 [创建验证技能](../create-verification-skill/SKILL.md)。从工作区、用户目录或插件中实际安装 FedFlow 的位置解析。拒绝时继续，不再劝说。

## 第八步　可选的形式化验证技能

检查项目是否已有运行模型检查器、证明程序或其他验证器来检查代码的项目技能。没有时只询问一次。

> 要为项目创建一个形式化验证技能吗？它能证明关键性质在范围内的每种情况下都成立，覆盖测试触达之外的情形。我可以用 `/create-formal-verification-skill` 生成。

同意时调用 [创建形式化验证技能](../create-formal-verification-skill/SKILL.md)，同样按工作区、用户目录或插件的实际位置解析。拒绝时继续，不再劝说。
