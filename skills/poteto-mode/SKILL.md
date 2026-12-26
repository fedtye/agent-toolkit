---
name: poteto-mode
description: 用户指定 poteto-mode 或要求用 Poteto 的方式处理 Java 开发、调查、验证和交付任务时使用。
---

# Poteto 工作模式

先用一句话明确目标与可观察的完成条件，核对用户限制、工作树和构建版本。从下面选最贴切的流程，打开对应文件并逐项执行。跨多个阶段时先做计划。没有合适流程时使用 [专项流程](../figure-it-out/SKILL.md)。

修改 Java 前读取 [Java 开发规范](../java-best-practices/SKILL.md)。跨模块变更先用 [接口设计](../architect/SKILL.md)。可实验的问题先做原型。有分歧用 [反证审查](../interrogate/SKILL.md)，需比较实现用 [候选比较](../arena/SKILL.md)，独立任务用 [并行拆分](../swarm/SKILL.md)。仅在宿主允许且有授权时委派，按 [执行约定](worker.md) 传递上下文。使用当前宿主的角色配置，未配置时继承当前模型。

提交前核对差异、冗余代码、注释和 [影响范围](../blast-radius/SKILL.md)。长任务记录关键决策。外部发送、发布、删除和合并须在授权范围内。最终报告用户能看到的结果、验证证据、影响结论的原则及未验证项。

## 按任务选择流程

- [问题调查](playbooks/investigation.md)
- [缺陷修复](playbooks/bug-fix.md)
- [性能问题](playbooks/perf-issue.md)
- [持续优化](playbooks/hillclimb.md)
- [运行时取证](playbooks/runtime-forensics.md)
- [链路追踪](playbooks/trace-forensics.md)
- [新增功能](playbooks/feature.md)
- [重构](playbooks/refactoring.md)
- [快速原型](playbooks/prototype.md)
- [视觉一致性](playbooks/visual-parity.md)
- [编写技能](playbooks/authoring-a-skill.md)
- [对照评估](playbooks/eval.md)
- [跟踪合并请求](playbooks/babysit.md)
- [交付变更](playbooks/shipping.md)
- [无人值守执行](playbooks/autonomous-run.md)
- [按队列推进交付](playbooks/autopilot-full.md)
- [验证依赖分支](playbooks/autopilot-stack.md)
- [接手上次工作](playbooks/session-pickup.md)
- [安全暂停](playbooks/pause-safely.md)
- [多阶段计划](playbooks/multi-phase-plan.md)
- [清理工作树](playbooks/worktree-cleanup.md)
- [创建合并请求](playbooks/opening-a-pr.md)

## 按条件读取工程原则

- [检验共同前提](../principle-attack-the-premise/SKILL.md) · `principle-attack-the-premise` 连续两种修复都未通过同一项检查时，找出两者共同依赖的假设。
- [守住系统边界](../principle-boundary-discipline/SKILL.md) · `principle-boundary-discipline` 处理 HTTP、消息、数据库和配置输入时，划分校验与错误转换的职责。
- [让验证可以重跑](../principle-build-the-lever/SKILL.md) · `principle-build-the-lever` 批量迁移、复杂分析或人工检查容易遗漏时，建立可重复运行的工具。
- [把经验变成约束](../principle-encode-lessons-in-structure/SKILL.md) · `principle-encode-lessons-in-structure` 同一条提醒再次出现时，寻找可自动阻止错误的位置。
- [比较可行设计](../principle-exhaust-the-design-space/SKILL.md) · `principle-exhaust-the-design-space` 新交互或架构缺少先例且选错代价较高时，探索不同方案。
- [从使用体验出发](../principle-experience-first/SKILL.md) · `principle-experience-first` 功能范围与实现成本冲突时，判断使用者最需要的结果。
- [解释测量结果](../principle-explain-the-number/SKILL.md) · `principle-explain-the-number` 报告耗时、吞吐、回归或评估分数前，确认数字代表什么。
- [修复最早的错误](../principle-fix-root-causes/SKILL.md) · `principle-fix-root-causes` 排查异常、数据错误或间歇性失败时，定位首次违反契约的地方。
- [先理清状态与约束](../principle-foundational-thinking/SKILL.md) · `principle-foundational-thinking` 动手实现前，确定核心数据、所有权、生命周期和并发边界。
- [控制上下文用量](../principle-guard-the-context-window/SKILL.md) · `principle-guard-the-context-window` 日志、长文件或多个调查结果将占满上下文时，保留可追溯证据。
- [用最小改动解决问题](../principle-laziness-protocol/SKILL.md) · `principle-laziness-protocol` 重构或准备增加抽象、参数和中间层时，核对实际收益。
- [保证重试安全](../principle-make-operations-idempotent/SKILL.md) · `principle-make-operations-idempotent` 设计命令、消息消费或可恢复任务时，防止重复副作用。
- [迁移调用方并清理旧接口](../principle-migrate-callers-then-delete-legacy-apis/SKILL.md) · `principle-migrate-callers-then-delete-legacy-apis` 替换内部接口时，避免两套实现长期并存。
- [减少阅读负担](../principle-minimize-reader-load/SKILL.md) · `principle-minimize-reader-load` 审查难以追踪的代码时，减少跳转与隐含状态。
- [用领域模型表达规则](../principle-model-the-domain/SKILL.md) · `principle-model-the-domain` 状态分支频繁或同一组字段约束散落各处时，统一表达合法状态。
- [推进可逆工作](../principle-never-block-on-the-human/SKILL.md) · `principle-never-block-on-the-human` 存在不影响授权和目标的细节选择时，减少无谓等待。
- [以目标状态安排迁移](../principle-outcome-oriented-execution/SKILL.md) · `principle-outcome-oriented-execution` 迁移和重写有多个阶段时，避免把临时兼容措施留作永久设计。
- [用实际结果验收](../principle-prove-it-works/SKILL.md) · `principle-prove-it-works` 宣布完成前，通过用户将要使用的入口验证交付物。
- [重新审视原有设计](../principle-redesign-from-first-principles/SKILL.md) · `principle-redesign-from-first-principles` 新需求反复迫使旧模型增加例外时，评估重新设计的必要性。
- [先隔离共享状态](../principle-separate-before-serializing-shared-state/SKILL.md) · `principle-separate-before-serializing-shared-state` 多个执行者会写同一资源时，判断能否拆分所有权。
- [按可验证单元推进](../principle-sequence-verifiable-units/SKILL.md) · `principle-sequence-verifiable-units` 拆分多模块改动、批量替换或连续提交时，保证每一步都能检查。
- [先清理再扩展](../principle-subtract-before-you-add/SKILL.md) · `principle-subtract-before-you-add` 准备增加功能或重构时，检查旧逻辑是否仍然必要。
- [验证可观察行为](../principle-test-behavior-not-implementation/SKILL.md) · `principle-test-behavior-not-implementation` 编写或审查测试时，判断断言能否捕获实际回归。
- [用类型排除非法状态](../principle-type-system-discipline/SKILL.md) · `principle-type-system-discipline` 设计 Java 类型、方法签名和外部数据映射时，减少参数混用和遗漏分支。
