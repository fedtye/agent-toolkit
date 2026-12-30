# 用工程原则调整方向

FedFlow 把 24 条原则分别做成技能。每个多步骤任务开始时，`/fed-mode` 阅读索引，完整读取当前任务触发的原则，在回复中说明用了哪条原则、改变了什么决定。

不用逐条调用原则。用名称来指明方向即可。每个名字对应一套具体规则，一句话就能比一段泛泛的指令更准确。

## 实际用法

智能体正要在已有的三个适配器上再加一个，你可以说：

```text
先清理再扩展。先删掉过时的适配器，再设计剩下的部分。
```

它看到构建通过就说完成了，可以这样要求：

```text
用实际结果验收。跑一遍真实导入流程，让我看写进去的记录。
```

两组并行尝试准备写同一分支时：

```text
先隔离共享状态。每个尝试用自己的工作树，不加锁。
```

这些短句之所以有效，是因为背后有具体规则。回复仍要说清原则改变了什么决定。只报原则名却没有对应选择，说明规则还没落到工作里。

## 24 条原则速查

### 核心

决定做多少、何时重新设计。

- [用最小改动解决问题](../../skills/principle-laziness-protocol/SKILL.md) · `principle-laziness-protocol` 重构、估算差异规模或准备增加抽象层和传递信号时，优先删除，选解决问题所需的最小改动。
- [先理清状态与约束](../../skills/principle-foundational-thinking/SKILL.md) · `principle-foundational-thinking` 写逻辑前确定核心类型和数据结构、基础设施与功能的先后次序、并发参与者共享的内容。
- [重新审视原有设计](../../skills/principle-redesign-from-first-principles/SKILL.md) · `principle-redesign-from-first-principles` 把新需求整合进现有设计时，假设它从第一天就存在，重新审视整体设计。
- [检验共同前提](../../skills/principle-attack-the-premise/SKILL.md) · `principle-attack-the-premise` 依赖同一前提的两次或更多修复未通过同一检查时，写明并直接检验前提，再试下一次修复。
- [先清理再扩展](../../skills/principle-subtract-before-you-add/SKILL.md) · `principle-subtract-before-you-add` 新增、重构或重写前先移除无用部分，在更简单的基础上继续。
- [减少阅读负担](../../skills/principle-minimize-reader-load/SKILL.md) · `principle-minimize-reader-load` 设计或评审难追踪的代码时，统计层次和隐藏状态，合并仅有一个调用者的包装层，缩小可变状态范围。
- [以目标状态安排迁移](../../skills/principle-outcome-oriented-execution/SKILL.md) · `principle-outcome-oriented-execution` 有明确阶段的迁移和重写要收敛到目标架构，避免留下临时兼容状态。
- [从使用体验出发](../../skills/principle-experience-first/SKILL.md) · `principle-experience-first` 权衡产品、体验和功能范围时，优先考虑用户获得的结果，不能只图实现方便。
- [比较可行设计](../../skills/principle-exhaust-the-design-space/SKILL.md) · `principle-exhaust-the-design-space` 交互或架构没有先例时，实现两到三个有竞争力的原型，对比后再定。
- [让验证可以重跑](../../skills/principle-build-the-lever/SKILL.md) · `principle-build-the-lever` 有一定复杂度时，写能执行或证明工作的工具，例如代码迁移程序、脚本或生成器，让审阅者可以重跑。

当智能体反复手工做同一件事，让它写出自己需要的工具或技能。每次执行都一样的步骤用脚本完成，判断交给智能体。

### 架构

决定状态、验证和兼容逻辑放在哪里。

- [用领域模型表达规则](../../skills/principle-model-the-domain/SKILL.md) · `principle-model-the-domain` 处理有状态逻辑、多分支或跨文件反复假定同一结构时，用状态机、类型模型、表、注册表、归约器、边界或合适的集合统一表示。
- [守住系统边界](../../skills/principle-boundary-discipline/SKILL.md) · `principle-boundary-discipline` 接入校验、错误处理和框架适配器时，在系统边界把关，内部信任类型，业务逻辑保持纯粹。
- [用类型排除非法状态](../../skills/principle-type-system-discipline/SKILL.md) · `principle-type-system-discipline` 设计类型或签名时，让非法状态无法表达，用专门的值类型区分基本值，并在边界解析外部数据。
- [保证重试安全](../../skills/principle-make-operations-idempotent/SKILL.md) · `principle-make-operations-idempotent` 设计可能遭遇崩溃和重试的命令、生命周期步骤或循环时，确保反复执行收敛到相同终态。
- [迁移调用方并清理旧接口](../../skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) · `principle-migrate-callers-then-delete-legacy-apis` 旧调用方还在使用原接口时，引入新内部接口、迁移调用方和删除旧接口在同一轮完成。
- [先隔离共享状态](../../skills/principle-separate-before-serializing-shared-state/SKILL.md) · `principle-separate-before-serializing-shared-state` 并发写同一资源时先拆分所有权，能消除共享就不加锁，只有真正的不变量才需要串行。

### 验证

决定哪些结果能当证据。

- [修复最早的错误](../../skills/principle-fix-root-causes/SKILL.md) · `principle-fix-root-causes` 调试时从每个症状追到最早出错的位置，在那里修复。只有处理的状态本身合法，防护判断才算修复。
- [按可验证单元推进](../../skills/principle-sequence-verifiable-units/SKILL.md) · `principle-sequence-verifiable-units` 批量修改、迁移或组织提交与 PR 时拆成小单元，每项先验证再继续，交付顺序应能逐步证明结果。
- [验证可观察行为](../../skills/principle-test-behavior-not-implementation/SKILL.md) · `principle-test-behavior-not-implementation` 新增、修改或保留测试时断言用户可见的行为。行为破坏时测试应失败，仅改内部实现时仍应通过。
- [解释测量结果](../../skills/principle-explain-the-number/SKILL.md) · `principle-explain-the-number` 测量之前以及相信、报告或使用提速、回归、吞吐、延迟和评估数字之前，找出限制因素并排除测错对象。
- [用实际结果验收](../../skills/principle-prove-it-works/SKILL.md) · `principle-prove-it-works` 任务结束、宣布完成之前，验证实际产物和真实入口。替代指标或编译成功不足以证明完成。

[/benchmark-checklist](../../skills/benchmark-checklist/SKILL.md) 把测量原则变成七个需要根据实际运行回答的问题。

### 委派

让并行工作保持有序。

- [控制上下文用量](../../skills/principle-guard-the-context-window/SKILL.md) · `principle-guard-the-context-window` 大段输出、长文件、反复读取或规划并行任务挤占上下文时，获准后交给子智能体批量阅读，主会话只留结论。
- [推进可逆工作](../../skills/principle-never-block-on-the-human/SKILL.md) · `principle-never-block-on-the-human` 准备询问是否继续可逆工作时，在授权内先完成并展示结果，让用户据此纠偏。

### 持续改进

- [把经验变成约束](../../skills/principle-encode-lessons-in-structure/SKILL.md) · `principle-encode-lessons-in-structure` 发现第二次写同一条指令时，把它转成 lint、元数据标志、运行时检查或脚本。

[/correct](../../skills/correct/SKILL.md) 能把这条原则用于整个仓库，详见[按自己的方式工作](09-make-it-yours.md)。

不用背下列表。先浏览一遍，下次看到某个行为本来可以用一句话纠正时，再回来查对应名称。用过几次就会记住。

下一章是[按自己的方式工作](09-make-it-yours.md)。
