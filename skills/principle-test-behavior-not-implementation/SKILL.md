---
name: principle-test-behavior-not-implementation
description: 编写或审查测试时，判断断言能否捕获实际回归。
---

# 验证可观察行为

从调用方描述输入、输出、错误和外部副作用。允许内部算法和私有方法重排。只有调用次数本身属于契约时才断言次数，例如重复付款。故意破坏该行为，确认测试能发现。
