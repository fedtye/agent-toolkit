# 搜索笔记

用户可以按标题或正文查找笔记，打开匹配项，并区分没有结果和搜索不可用。

## 子功能

- `search-open` 从每个支持的浏览器入口打开搜索。
- `search-match` 返回标题和正文命中项，不修改笔记数据。
- `search-open-result` 在编辑器中打开结果。
- `search-empty` 无匹配时显示完整空状态。
- `search-clear` 移除查询，恢复最近笔记视图。
- `search-cli` 在终端返回同一批匹配笔记。

## 用户如何进入

- 选择浏览器工具栏上的 `Search` 按钮。
- 焦点位于可编辑区域之外时在浏览器按 `/`。
- 在终端运行 `notes search <query>`。

## 用 control-notes 操作

前置条件

- Notes 在 `http://127.0.0.1:4173` 健康运行。
- 一次性数据目录中有标题为 `Quarterly plan`、正文为 `Draft budget` 的笔记。
- `control-notes doctor` 返回预期 URL 和数据目录。

操作步骤

- **工具栏入口**。选择 `Search`，执行 `control-notes browser click --role button --name "Search"`。出现 `Search notes` 对话框，焦点位于搜索框。
- **键盘入口**。关闭对话框，聚焦页面并按 `/`，执行 `control-notes browser press --key "/"`。出现相同对话框，页面没有插入斜杠。
- **标题匹配**。输入 `quarterly`，执行 `control-notes browser fill --role searchbox --name "Search notes" --value "quarterly"`。`Search results` 列表包含 `Quarterly plan`，不含 `Grocery list`。
- **正文匹配**。改搜 `budget`，执行 `control-notes browser fill --role searchbox --name "Search notes" --value "budget"`。仍能看到 `Quarterly plan` 和正文匹配片段。
- **打开结果**。选择 `Quarterly plan`，执行 `control-notes browser click --role link --name "Quarterly plan"`。对话框关闭，编辑器标题为 `Quarterly plan`。
- **空状态**。重新打开搜索并输入 `volcano`，执行 `control-notes browser fill --role searchbox --name "Search notes" --value "volcano"`。搜索完成后出现 `No matching notes` 状态。
- **清空查询**。选择 `Clear search`，执行 `control-notes browser click --role button --name "Clear search"`。搜索框为空，`Recent notes` 区域替代结果列表。
- **CLI 命中**。终端执行 `control-notes cli -- notes search "quarterly" --format json`。退出码为 `0`，标准输出只含一个标题为 `Quarterly plan` 的对象。
- **CLI 未命中**。搜索不存在的值，执行 `control-notes cli -- notes search "volcano" --format json`。退出码为 `0`，标准输出为 `[]`。
- **取证**。记录有结果的状态。执行 `control-notes browser snapshot --aria --path artifacts/search/results.aria.txt` 和 `control-notes browser screenshot --path artifacts/search/results.png`。两份产物都标识 Notes、查询和 `Quarterly plan`。

## 注意事项

- 编辑器或搜索框有焦点时，按 `/` 会输入字符，不会打开搜索。
- 结果经过短暂防抖才刷新。等待结果列表或空状态，避免固定时长休眠。
- 默认排除归档笔记，除非用户启用 `Include archived`。
- CLI 默认输出便于人阅读的文本。使用 `--format json` 做稳定断言。
- 打开结果会改变浏览器状态。验证下一次查询前重新打开搜索。
