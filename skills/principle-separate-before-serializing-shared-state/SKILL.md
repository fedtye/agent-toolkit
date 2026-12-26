---
name: principle-separate-before-serializing-shared-state
description: 多个执行者会写同一资源时，判断能否拆分所有权。
---

# 先隔离共享状态

先尝试每个测试独立临时目录、按业务键分区或不可变快照。确需互斥时明确锁覆盖的进程、顺序和超时。用同步屏障制造真实竞争，核对丢失更新和死锁。
