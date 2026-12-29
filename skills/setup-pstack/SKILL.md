---
name: setup-pstack
description: 设置 Java Dev Flow 各角色使用的模型和推理预算时使用。
---

# 配置角色模型

核对宿主实际提供的模型、当前角色配置和用户预算。分别确认开发、评审、文字和批量工作所需能力。无法确认的模型使用 inherit-parent，不编造型号。

在 Cursor 中经授权将选择合并到 ~/.cursor/rules/pstack-models.mdc，保留无关项。使用中文 description 和 alwaysApply 为 true 的文件头，正文按角色逐行列出选择。其他宿主按其能力提供对应配置。回读核对，注明未生效的选项。
