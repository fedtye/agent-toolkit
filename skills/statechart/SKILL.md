---
name: statechart
description: 运行 TLC 检查 TLA+ 模型或分析 Lean 4 证明，生成 Mermaid 图和中文结论。
---

# 验证状态机与证明

在本目录执行 `scripts/statechart SPEC.tla --config SPEC.cfg --out DIR` 或 `scripts/statechart FILE.lean THEOREM --out DIR`，输出目录须为空或尚不存在。可选 --view，只有 Lean 支持 --tactics。首次运行可能通过 mise 下载工具，先确认环境与源码可信。

TLA+ 阅读 report.md 和 chart.mmd，超过 500 个状态时可能只生成反例路径。把最短反例逐步映射为 Java 测试，注明模型省略项。Lean 使用 v4.34.1，先读 lemmas.mmd 再看 proof.mmd，区分未完成证明、自定义公理和原生计算。按 [绘图说明](references/render.md) 交付图、命令和限制。
