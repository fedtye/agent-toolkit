# 重构

**你负责守住契约。改结构，保持行为。** 新增行为走[新增功能](feature.md)，纠正行为走[缺陷修复](bug-fix.md)。

清理过程中发现缺失功能或真实缺陷，另立任务，先按已锁定的契约交付结构调整。允许重新设计，但要明确指出并转入新增功能。大型或跨多处的结构调整交给 [figure-it-out](../../figure-it-out/SKILL.md)。本流程适合聚焦的中小改动。

1. 先锁定行为契约。追踪受影响子系统，理解公开签名、异常、序列化和事务语义。在移动任何结构前，用刻画测试、快照或等价性工具记录当前行为。没有覆盖就先补。类型检查与静态检查不能锁定行为。
2. 根据 [principle-model-the-domain](../../principle-model-the-domain/SKILL.md) 指出缺少的结构。现有代码即便平淡，只要结构清晰、影响局部就保留。改造须消除分支或非法状态，避免增加间接层。
3. 写明目标结构。依据[基础思考](../../principle-foundational-thinking/SKILL.md)和[从头审视设计](../../principle-redesign-from-first-principles/SKILL.md)，描述今天重建时应有的模块布局、类型和调用图。跨函数边界时先运行 [architect](../../architect/SKILL.md)。
4. [先清理再扩展](../../principle-subtract-before-you-add/SKILL.md)。引入新结构前删除死代码，折叠单一调用者的包装层，去掉重复校验和孤立引用。遵循[最小改动](../../principle-laziness-protocol/SKILL.md)，只交付达到目标结构所需的变化。撤回“可能有用”的推测性清理。
5. 每步保持行为，锁定契约的检查始终通过。调整 API 时[同批迁移所有调用方并删除旧 API](../../principle-migrate-callers-then-delete-legacy-apis/SKILL.md)，不留兼容层或新旧并行路径。每次重命名都对照实际文件抽查，字符串、说明文字、反向引用、反射、服务发现及配置最容易漏。把机械改动委派给使用重构模型的子智能体<!-- fedflow:model -->，默认 `claude-opus-5-5-xhigh-fast`<!-- /fedflow -->。限定文件路径、迁移名称及必须维持的行为，按主流程“子智能体”一节选择推理强度。
6. [在真实产物上证明](../../principle-prove-it-works/SKILL.md)行为不变，编译通过还不够。较大调整要做等价性检查。用脚本比较新旧输出、在新代码上回放基线，或用对应控制技能在真实入口做冒烟验证。
7. 确认改动值得保留。成功标准是[减少阅读负担](../../principle-minimize-reader-load/SKILL.md)。如果没有任何地方更容易读，就撤回本次改动。
8. 获准后变基整理成有序小提交。先删减，再改结构，最后做后续清理。按照[按可验证单元推进](../../principle-sequence-verifiable-units/SKILL.md)，每个行为不变的片段都通过检查后再继续。进入[创建合并请求](opening-a-pr.md)流程。

**回复**中写明改了什么结构、如何锁定行为、等价证据、阅读负担变化、交付和撤回的部分。不得引入新行为。
