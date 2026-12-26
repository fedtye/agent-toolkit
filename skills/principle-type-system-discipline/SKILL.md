---
name: principle-type-system-discipline
description: 设计 Java 类型、方法签名和外部数据映射时，减少参数混用和遗漏分支。
---

# 用类型排除非法状态

把同为 long 的订单号和用户号建成不同值类型。入口解析并校验，内部接收具体类型。有限分支优先用穷尽式枚举表达式或受支持的密封类型。已有协议定义时复用生成模型，详见 java-best-practices。
