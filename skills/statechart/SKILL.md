---
name: statechart
description: 使用 /statechart 时，用 TLC 检查 TLA+ 模型或审查 Lean 4 证明，绘制 Mermaid 图。报告 TLA+ 最短错误路径，用通俗中文解释 Lean 4 引理图、证明树、缺口、失败步骤、原生代码和自定义公理。
---

# 验证状态机与证明

用用户熟悉的说法画出 TLA+ 系统的状态转移，或者 Lean 4 证明如何成立。

## 运行

`scripts/statechart` 调用 `scripts/statechart.ts`。可使用 Node 22.18 至 22.x、Node 23.6 及以上、Bun 1.1.5 及以上或 Deno 2.0 及以上。在原生 Windows 上，用相同版本要求的 Node 执行 `node --disable-warning=ExperimentalWarning <技能目录>/scripts/statechart.ts`。第一个位置参数决定使用 TLA+ 还是 Lean 4。两种模式的 `--out DIR` 都必须指向新目录或空目录。执行前确认环境、源码及视图模块可信。

### TLA+ 模型

在仓库外的临时目录编写 TLA+ 规约和配置，并执行以下命令。将占位符替换为实际路径。

```sh
<技能目录>/scripts/statechart SPEC.tla [--config FILE] [--view FILE] [--out DIR]
```

首次运行 TLA+ 会用 mise 安装 TLC 与 Java，需要联网。`--tactics` 只适用于 `.lean`，用于 `.tla` 会返回退出码 2。

### Lean 4 证明

输入文件应是固定使用 Lean `v4.34.1` 的 `.lean` 文件，或不带 `lean-toolchain` 的独立 `.lean` 文件。

```sh
<技能目录>/scripts/statechart FILE.lean THEOREM [--view FILE] [--tactics] [--out DIR]
```

- `THEOREM` 接受完整声明名，或 `FILE.lean` 中唯一的点分后缀。不安全的声明和非定理定义会返回 2。
- `--out` 指向仓库外的临时目录，避免把图放进工作树。省略时输出到 `FILE.lean` 旁的 `<定理短名>-proof`。
- `--view FILE` 把通俗语言的视图模块应用到 `lemmas.mmd` 和 `proof.mmd`。
- `--tactics` 在 `proof.mmd` 的框内显示 Lean 策略原文。
- `--config` 仅用于 TLA+，与 `.lean` 一起使用返回 2。
- 工具链依次查找 `LEAN_SYSROOT`、在包根目录从 `PATH` 找到的 `lean` 和 `lake`、由 `mise` 的 `http:lean` 固定安装的 `v4.34.1`。解析到的每个二进制文件都必须报告 `v4.34.1`。其他版本锁定或实际版本都返回 2。
- 对 Lake 包运行时会在原地调用 `lake setup-file`。它会写入 Git 忽略的 `.lake/`，包中没有 `lake-manifest.json` 时还可能创建该文件。先将整个包复制到临时目录，避免影响工作树。

## TLA+ 工作流程

### 编写规约

- 将和用户确认的每条规则写成 `INVARIANT`。可以检查界面、结果、存储值或消息。缺哪个变量就加哪个，绝不为了通过而削弱规则。
- 把 `Next` 写成动作的析取，例如 `YouPressPlay \/ YouPressStop`。否则 TLC 会把每一步都命名为 `Next`。
- 没有可走步骤的状态即使是合法终态也会违反 `NoDeadlock`。如果已有 `INVARIANT` 或 `PROPERTY` 使用这个名称，死锁检查名改为 `CHECK_DEADLOCK`。在 `Next` 中加入保持终态不变的动作，例如 `Done == phase \in {"paid", "failed"} /\ UNCHANGED vars`，并在 `step()` 中为它加标签。

### 选择图的形态

在 `--view FILE` 模块中放入用户熟悉的状态名、箭头标签、阶段、颜色和标题。导出的 `state(vars)` 决定图形。

- 返回字符串画平面图，例如 `export const state = (v) => (v.paid ? "已付款" : "付款中");`。
- 返回数组画带父状态的图，例如 `export const state = (v) => v.main.split(".");`。
- 返回对象时每个键画一个并行区域，例如 `export const state = (v) => ({ 播放: v.playback, 音量: v.volume });`。

用用户能看到或关心的东西命名，如“付款中”“已持有租约，等待写入”，省略变量名。在 `vars` 中，TLA+ 序列是从 1 开始编号的对象，所以 `v.pc[1]` 对应 `pc[1]`。集合对应数组。

导出 `step(action, from, to)`，依据 TLC 动作名和前后的 `vars` 给箭头加标签。写用户看到的事情，如“你按下播放键”“连接失败”，不写代码或 TLA+ 动作名。两个动作产生相同的图上转移时，使用相同标签，共用一根箭头。

步骤需要前置条件时，在末尾用方括号写出用户的说法，例如 `你按下播放键 [文件加载时]`。并行区域图中不要手写其他区域的条件，命令会自动加上 `[when Offline]` 之类的条件，自定义方括号会覆盖它们。未标出的值决定目标状态时，在标签里直接写明结果，如“读取成员名单失败”。

视图还可以导出三个可选项。

- `group(vars)` 返回阶段名。若一个图上状态对应的模型状态分别属于多个组，该状态不会着色。
- `colors` 把各组映射到 `blue`、`orange`、`purple`、`yellow`、`teal`、`tan` 或 `pink`。
- `title` 设置图标题。

`state()`、`group()`、`step()` 只能依赖各自的参数。命令对每个模型状态最多各调用一次 `state()` 和 `group()`，对每一步最多调用一次 `step()`。绘图和 `report.md` 共用这些结果。

仍停留在同一个状态标签内的步骤会被省略。若用户必须看到这一步，就拆开该标签。

目标是最多 20 根箭头。先降低 `state()` 的标签粒度，合并行为相同的值，去掉用户不需要的细节，例如返回后没有任何影响的在途调用。保留所有错误路径上的状态和全部标记。绝不能将 `breaks` 降为 `mayBreak`，也不能合并违反不同规则的状态。图仍太复杂时，让 `step()` 对不必要的步骤返回 `null`，例如全局重置或重复箭头。隐藏步骤须遵守四条规则。

1. 所有图上状态仍可从某个起始状态沿箭头到达。
2. 模型中可以继续走的每个图上状态，至少保留一根出箭头。
3. 同一根箭头对应的步骤要么全隐藏，要么全保留，避免缩窄其成立条件。
4. 交付时列出隐藏的步骤。

### 解读 TLA+ 报告

- 若图上某状态背后的每个模型状态都违反规则，标为 `breaks`。若只有一部分违反，标为 `mayBreak`。图例按标记列出违反的规则，多条规则会合到同一标记，交付时务必写清哪个状态违反哪条规则。并行区域图中，如果包含某状态的每种区域组合都有可能违反规则，该状态就会有标记。若某种组合可能违规，且其中没有状态带标记，就给组合内每个状态都加标记。
- TLC 遇到违规状态后仍会继续探索，图里会出现错误后的状态，无界模型可能永远跑不完。缩小常量或加 `CONSTRAINT`。
- 使用 `VIEW` 或 `SYMMETRY` 时，TLC 以一个代表状态合并等价状态。箭头可能指向代表状态，和步骤实际到达的状态不同，`report.md` 会注明。
- 对超过 `CONSTRAINT` 或 `ACTION_CONSTRAINT` 的状态，TLC 仍检查规则，但不探索后继，也不检查死锁。仅当最短错误路径在越界状态结束时才画该状态，路径见 `report.md`。被 `ACTION_CONSTRAINT` 排除的步骤之后也会检查规则，即使其他路径能到达相同后继状态。仅当最短错误路径以该步骤结束时才画出它。
- 命令先按原配置用单个工作线程运行 TLC。每发现一条违规规则，移除该规则并重跑，直到没有规则被违反。首次发现违规后，每次重跑最多探索 100,000 个不同状态。达到上限或出错中止时，`report.md` 会在 `Rules not checked` 下列出跳过的规则，图上不标记。它们可能成立，也可能被违反。移除配置中已违反的规则或缩小模型后再检查。限制状态数的模块改变了 TLC 的变量顺序，重跑 `PROPERTY` 可能给出不同反例。
- `tlc.out` 保存原始配置下的 TLC 输出。若图中省略了某条违规规则的错误路径，发现它的那次运行输出保存在 `tlc-RULE.out`。Java 带 `-XX:+UseParallelGC` 运行、TLC 重复第一条警告时，`tlc.out` 只记录一次，因为 TLC 的 `-tool` 输出省略重复项。

## Lean 4 工作流程

每次运行只对 `FILE.lean` 做一次精化处理，最多向 `--out` 写入四个文件。

- `lemmas.mmd` 用 `flowchart TD` 画定理依赖，最多 60 个节点。各引理短名上方显示文档摘要，按单词或分句边界截断。图例的 `Arrows mean uses` 表示箭头指向用到的项。实线只跨越编译器辅助项，`via def` 虚线跨越用户定义、不透明声明或归纳类型，粗线标出最短未证路径。
- 定理包含策略步骤时，`proof.mmd` 用 `flowchart TD` 画证明树，最多 40 个块。框中省去类型和绑定器前言，嵌套分支去掉 `mp.` 等重复父前缀。标准分支标签 `mp`、`mpr`、`inl`、`inr`、`zero`、`succ`、`nil`、`cons`、`true`、`false` 会由工具转为通俗英文。未传 `--tactics` 时隐藏原始策略脚本，展示命题、新的局部假设、调用的引理及结果。结果包括已证 `Proven`、未证缺口 `Unproven gap (sorry)`、步骤失败 `Failing step`、待证目标 `Open goal` 和依赖未证缺口 `Depends on unproven gap`。
- `report.md` 列出审计结论、最短未证路径、完整公理清单、每块未截断的假设、目标与策略脚本、引理陈述和仅针对目标定理的 Lean 诊断。
- `facts.json` 保存 `scripts/lean/Extract.lean` 提取的 `format: 1` JSON。

### 编写 Lean 4 视图

在 `--view FILE` 模块里用通俗中文设置标题、命题摘要、组名和分支描述。

- `title` 为字符串或 `{ lemmas?: string, proof?: string }`。
- `lemma(info)` 返回通俗字符串、`{ label, group?, hide? }` 或 `undefined`，也可以用 `null` 隐藏无问题的辅助引理。
- `group(info)` 返回替换原始模块名的子图标题，或 `null`、`undefined`。
- `branch(info)` 为证明树节点返回通俗字符串或 `{ label, detail? }`。`info` 含 `"root"`、`"root.0"` 等稳定的 `id`，以及 `goal`、`newHyps`、`tactics`、`lemmas`、`status`、`caseTag`、`rawCaseTag`、`depth`、`isRoot`、`isLeaf`、`times`。当 `times > 1` 且折叠的分支目标不同时，`info.goal` 为 `""`，`info.newHyps` 为空。
- `caseLabel(tag, info)` 返回分支边的通俗标签或 `undefined`。

编译器强制执行三条可靠性规则。

1. 不能隐藏目标定理、含 `sorry` 或失败步骤的节点、自定义公理、原生计算节点，以及依赖未证缺口或公理的引理。尝试隐藏将返回 2。
2. 视图不能改变信任分类或把未证分支涂绿。状态类别、红色或琥珀色形状、粗边和信任徽记始终来自 Lean 的实际结果。
3. 隐藏无问题的辅助引理时，编译器会跨过它连接传递依赖边，保留所有公理以保证 `checkAxioms` 与 `Lean.collectAxioms` 一致，并在图例和 `report.md` 记录隐藏数量。

### 退出码与信任边界

- `0` 表示证明已闭合，最多使用 `propext`、`Classical.choice` 和 `Quot.sound`。
- `1` 表示审计有发现，包括 `sorry`、目标定理中的失败步骤、待证目标、`native_decide` 或 `Lean.ofReduceBool` 等未经检查的原生代码，或自定义公理。
- `2` 表示参数无效、`--view` 导出错误或违反可靠性规则、Lean 固定版本不受支持、文件带 `module` 头、定理缺失或有歧义，或 `checkAxioms`、`checkTree` 的不变量检查失败。
- `130` 或 `143` 分别表示 `SIGINT` 或 `SIGTERM` 中断运行，工作进程组已终止，没有写入输出。

提取策略时会精化包内代码。Lean 图用于解释证明，仍需独立构建或执行公理验证检查。

## 展示图形

用 `mermaid` 代码块展示 TLA+ 的 `chart.mmd`。Lean 4 先展示 `lemmas.mmd`，需要深入时再看 `proof.mmd`。

TLA+ 全图预算为 TLC 按原配置计算的 500 个状态。超过 500 时只画错误路径，若没有规则被违反就不写 `chart.mmd`。仍然逐条检查规则，`report.md` 会给出状态数和每条错误路径。要画全图，缩小模型。

用户要求图片或图太大难以阅读时，按 [绘图说明](references/render.md) 使用 Pele。除非用户指定，否则不换渲染器。

## 交付

交给用户每张图、对应的 Mermaid 源码，以及将文件重新生成到新 `--out` 目录的命令。

- TLA+ 每个错误写一行，列出规则、用户描述该规则的原话，以及 `report.md` 中带编号的路径。说明模型省略了什么，`--view` 隐藏了哪些步骤。
- Lean 4 先交付通俗的 `lemmas.mmd` 引理图，再提供可选的 `proof.mmd` 证明树。列出每条未证路径和 `report.md` 的退出结论，注明 `--view` 隐藏的辅助引理。

若 TLA+ 模型描述实际代码，把每条错误路径逐动作重放到真实代码上，用 Java 测试或现场操作复现。若没有出现错误，先把模型视为有误，直到取得相反证据。
