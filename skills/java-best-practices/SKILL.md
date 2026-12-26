---
name: java-best-practices
description: 阅读、设计、编写或审查 Java 代码时使用，涵盖类型建模、事务、并发和测试。
---

# Java 开发规范

先读 [类型约束](../principle-type-system-discipline/SKILL.md)，检查 pom.xml、Gradle 工具链和 CI 实际设置的语言级别。优先使用项目已有依赖，避免为了示例提升 JDK。

边界、建模和资源管理按 [Java 实践](references/patterns.md) 执行。修改后运行最窄测试和受影响模块验证。交付时列出契约变化、兼容性、实跑命令与结果。
