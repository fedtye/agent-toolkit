# 组合示例

- 重试导致重复下单。先用 how 追到事务边界，再用 tdd 固定超时重放，最后用 blast-radius 查看旧消费者。
- 接口延迟增加。用 benchmark-checklist 核对负载，再让 poteto-mode 按链路追踪流程识别瓶颈。
- 多模块替换 API。用 architect 比较签名，按迁移原则排调用方，最后使用 create-verification-skill 留下复验方式。
