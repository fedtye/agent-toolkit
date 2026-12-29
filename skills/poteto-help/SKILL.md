---
name: poteto-help
description: 查询 Java Dev Flow 的命令、选择工作流程或了解各技能差异时使用。
---

# 选择合适的技能

按用户目标定位下列条目，读完对应文件再推荐一个入口，附一个能直接使用的中文请求。用户仅咨询用法时不执行任务。工程原则与具体流程见 [主入口](../poteto-mode/SKILL.md)。另见 [组合示例](references/recipes.md) 和 [提问方法](references/prompting.md)。

- [先设计接口](../architect/SKILL.md) · `architect` 设计跨方法或模块的 Java 变更，先确定数据类型、签名和状态归属。
- [比较候选实现](../arena/SKILL.md) · `arena` 同一目标有多种实现路径，需要独立试做和交叉评审时使用。
- [提炼个人工作方式](../automate-me/SKILL.md) · `automate-me` 用户希望根据历史偏好创建或更新自己的模式 Skill 时使用。
- [核验性能结论](../benchmark-checklist/SKILL.md) · `benchmark-checklist` 设计 Java 基准或审查吞吐、延迟和资源消耗数据时使用。
- [检查改动影响范围](../blast-radius/SKILL.md) · `blast-radius` 提交前追查差异之外可能失效的调用方、契约和运行环境。
- [说得直白些](../bro/SKILL.md) · `bro` 用户要求把上一条回复改成简短易懂的中文时使用。
- [消除反复发生的错误](../correct/SKILL.md) · `correct` 同类开发失误在仓库中多次出现，需要从结构上预防时使用。
- [建立形式化验证流程](../create-formal-verification-skill/SKILL.md) · `create-formal-verification-skill` 为高风险并发、重试和状态转换建立项目专用验证 Skill。
- [建立应用验收流程](../create-verification-skill/SKILL.md) · `create-verification-skill` 为当前项目建立能从真实用户入口执行的验证 Skill 和功能地图。
- [设计专项工作流程](../figure-it-out/SKILL.md) · `figure-it-out` 大规模迁移或跨模块任务无法套用现有流程时使用。
- [追踪实际运行过程](../how/SKILL.md) · `how` 解释代码如何运行、职责放在哪里或请求经过哪些组件。
- [复述任务意图](../in-your-own-words/SKILL.md) · `in-your-own-words` 用户要求确认理解、澄清目标或复述需求时使用。
- [对方案提出反证](../interrogate/SKILL.md) · `interrogate` 对设计、变更或结论做对抗式审查，寻找可复现的反例。
- [回顾本轮进展](../ketchup/SKILL.md) · `ketchup` 总结用户上一条实质消息以来本会话发生的变化和待决事项。
- [用短视频回顾进展](../ketchup-video/SKILL.md) · `ketchup-video` 用户明确要求把本轮变化做成带中文字幕的短视频时使用。
- [维护形式化验证](../maintain-formal-verification-skill/SKILL.md) · `maintain-formal-verification-skill` 代码变化后更新现有模型、证明与验证 Skill，区分模型过时和真实缺陷。
- [维护应用验收流程](../maintain-verification-skill/SKILL.md) · `maintain-verification-skill` 检查现有项目验收 Skill 和功能地图是否仍匹配真实应用。
- [为机器人制作操作页](../make-bot-ui/SKILL.md) · `make-bot-ui` 通过本地控制页触发 Grok Bot 的 webhook，或按要求在 Tailscale 内提供访问。
- [审查注释与规避措施](../no-comments/SKILL.md) · `no-comments` 用户希望清理冗余注释或识别靠长注释解释的实现问题时使用。
- [精简面向智能体的规则](../no-prose/SKILL.md) · `no-prose` 审计文档与规则，把可执行约束转成自动检查，并评估保留文字的价值。
- [恢复近期上下文](../recall/SKILL.md) · `recall` 跨会话找回最近工作、未完成事项和当前分支状态时使用。
- [复盘会话并更新经验](../reflect/SKILL.md) · `reflect` 从当前对话提炼长期有效的经验，定位应该修改的现有 Skill。
- [用专业术语重述问题](../reframe/SKILL.md) · `reframe` 帮助用户掌握领域术语、查找相邻领域方法并改写技术描述。
- [配置角色模型](../setup-pstack/SKILL.md) · `setup-pstack` 设置 Java Dev Flow 各角色使用的模型和推理预算时使用。
- [深化任务要求](../sharpen/SKILL.md) · `sharpen` 用户希望改进提示词的专业深度，同时保持原任务范围时使用。
- [记录关键决策](../show-me-your-work/SKILL.md) · `show-me-your-work` 长任务或无人值守工作需要可审阅的决策记录时使用。
- [验证状态机与证明](../statechart/SKILL.md) · `statechart` 运行 TLC 检查 TLA+ 模型或分析 Lean 4 证明，生成 Mermaid 图和中文结论。
- [并行拆分任务](../swarm/SKILL.md) · `swarm` 用户要求并行处理可分离工作并汇总结果时使用。
- [用失败测试驱动修复](../tdd/SKILL.md) · `tdd` 用户要求 TDD、回归测试，或缺陷有清晰低成本的本地复现路径时使用。
- [讲清一项技术工作](../teach/SKILL.md) · `teach` 把运行机制和历史原因结合起来，教读者理解一项变更。
- [撰写技术文档](../technical-writing/SKILL.md) · `technical-writing` 编写 Java 项目指南、接口参考、设计说明、提交信息或合并请求时使用。
- [精简文字](../unslop/SKILL.md) · `unslop` 润色回复、技术说明或审查意见，去掉空泛和机械化表达。
- [追溯设计缘由](../why/SKILL.md) · `why` 解释设计动机、历史取舍、阈值来源或回归原因时使用。
- [Java 开发规范](../java-best-practices/SKILL.md) · `java-best-practices` 阅读、设计、编写或审查 Java 代码时使用，涵盖类型建模、事务、并发和测试。
- [Poteto 工作模式](../poteto-mode/SKILL.md) · `poteto-mode` 用户指定 poteto-mode 或要求用 Poteto 的方式处理 Java 开发、调查、验证和交付任务时使用。
