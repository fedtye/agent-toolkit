---
name: principle-migrate-callers-then-delete-legacy-apis
description: 替换内部接口时，避免两套实现长期并存。
---

# 迁移调用方并清理旧接口

列出源码、反射、配置、序列化和生成代码中的引用。先迁移调用方，再删除旧入口，干净构建所有依赖模块。对外发布的接口需按兼容承诺安排弃用窗口和迁移说明。
