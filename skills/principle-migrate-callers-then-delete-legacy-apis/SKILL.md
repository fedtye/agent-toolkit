---
name: principle-migrate-callers-then-delete-legacy-apis
description: 引入新内部 API 而旧调用方仍存在时使用。同一轮迁移调用方并删除旧 API，避免留下兼容层。
---

# 迁移调用方并清理旧接口

更新测试，让它们断言新契约。删除那些只保护重构前实现细节的测试。

**适用条件**

- 没有外部用户依赖向后兼容性。
- 项目能承受协调一致的破坏性变更。
- 新 API 是简化或重构工作的一部分。
