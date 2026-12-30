# 创建笔记

用户可以从浏览器或 CLI 保存带标题的笔记，取消未完成的草稿，再从第二个用户视图确认已保存的笔记。

## 子功能

- `create-open` 从每个浏览器入口打开空白编辑器。
- `create-save` 持久化标题和正文。
- `create-cancel` 丢弃未完成的浏览器草稿。
- `create-cli` 在终端创建同样结构的笔记。

## 用户如何进入

- 选择浏览器工具栏上的 `New note` 按钮。
- 焦点位于可编辑区域之外时在浏览器按 `n`。
- 终端运行 `notes create --title <title> --body <body>`。

## 用 control-notes 操作

前置条件

- Notes 在 `http://127.0.0.1:4173` 健康运行。
- 不存在标题为 `Release checklist` 的笔记。
- `control-notes doctor` 返回预期 URL 和一次性数据目录。

操作步骤

- **打开编辑器**。选择 `New note`，执行 `control-notes browser click --role button --name "New note"`。出现 `Note editor` 表单，焦点位于 `Title` 文本框。
- **输入内容**。输入标题和正文，执行 `control-notes browser fill --role textbox --name "Title" --value "Release checklist"` 和 `control-notes browser fill --role textbox --name "Body" --value "Tag and publish"`。`Save note` 按钮变为可用。
- **保存笔记**。选择 `Save note`，执行 `control-notes browser click --role button --name "Save note"`。出现 `Note saved` 状态，标题为 `Release checklist`。
- **确认持久化**。回到列表重新打开笔记，执行 `control-notes browser click --role link --name "All notes"` 和 `control-notes browser click --role link --name "Release checklist"`。编辑器显示已保存的两项内容。
- **取消草稿**。新建笔记，输入 `Discard me` 后选择 `Cancel`。执行 `control-notes browser click --role button --name "New note"`、`control-notes browser fill --role textbox --name "Title" --value "Discard me"`、`control-notes browser click --role button --name "Cancel"`。返回列表，找不到 `Discard me` 链接。
- **CLI 入口**。创建第二篇笔记，执行 `control-notes cli -- notes create --title "CLI note" --body "Created from terminal" --format json`。退出码为 `0`，标准输出含新笔记 ID 和标题。
- **取证**。从 `All notes` 重新打开两篇保存的笔记。执行 `control-notes browser snapshot --aria --path artifacts/create-note/list.aria.txt` 和 `control-notes browser screenshot --path artifacts/create-note/list.png`。产物显示 `Release checklist` 和 `CLI note`。

## 注意事项

- 文本框有焦点时按 `n` 会输入字符，不会打开新编辑器。
- 保存时标题会去除首尾空白。对渲染后的标题做断言，不用草稿值。
- 保存状态本身不足以证明成功。必须从列表重新打开笔记。
- 清理测试数据时移除 `Release checklist` 和 `CLI note`，保留证据。
