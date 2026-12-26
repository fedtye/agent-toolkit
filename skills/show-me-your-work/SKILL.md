---
name: show-me-your-work
description: 长任务或无人值守工作需要可审阅的决策记录时使用。
---

# 记录关键决策

在允许写入的位置创建 TSV，按 [模板](references/decision-log-template.tsv) 保持字段顺序。每个改变方向的决定记录一次，包含依据和可复验结果，排除密钥、私密对话与内部推理。

在本技能目录执行 `bash scripts/log.sh "$LOG" 复验 使用单线程 排除调度干扰 "测试报告第3行" 仍可复现`。先设置 LOG 为日志路径。完成时检查六列、时间顺序和证据，并附日志位置。
