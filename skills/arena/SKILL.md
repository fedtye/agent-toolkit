---
name: arena
description: 调用 /arena、要求多方案竞赛，或复杂产物只尝试一次容易选错结构时使用。并行生成 N 份候选，选定底稿，吸收其余候选的优点。
---

# 比较候选实现

启动任何工作前先建待办清单，界定任务、并行试做、交叉评审、选择底稿、整合、验证各占一项。委派须有授权且宿主支持，模型选择遵循宿主限制。条件不具备时说明缺口，不能将自行比较算作独立评审。

## A．界定任务

所有候选收到同一份提示，因此提示就是共同契约。

1. 写清每位参赛者要产出的交付物。
2. 从本次任务的成功条件中提炼 3 至 6 条具体、可打分的标准。它们供 D 阶段选择者使用，参赛者只能看到任务。
<!-- fedflow:arena-model -->
3. 读取 [角色配置](../setup-fedflow/SKILL.md) 中的 `arena runners` 行（Cursor 使用 `~/.cursor/rules/fedflow-models.mdc`）。上游默认席位为 `claude-fable-5-2-high`、`claude-opus-5-5-high-fast`、`gemini-4-neon-xhigh`。遇到 `auto` 或 `inherit-parent` 就继承父模型，省略 `model` 并启动 `generalPurpose`。若 Task 拒绝模型标识，改用同家族最接近的有效标识或取消该席位，至少保留两位，并说明变化。判断家族先去掉开头的 `cursor-`，再按最长前缀匹配 `claude-fable-*`、`claude-*`、`gemini-*`。其余取首个连字符之前的文本。设计方向多时增加席位。瓶颈在生成量且对判断差异不敏感时可重复使用同一模型。按 [Fed 工作模式](../fed-mode/SKILL.md) 的子智能体规则选择推理强度。
<!-- /fedflow -->
4. 遵循 [先隔离共享状态](../principle-separate-before-serializing-shared-state/SKILL.md)，每份候选有独立输出位置。优先用 Git 工作树，否则用 `/tmp/arena-<slug>/candidate-<n>/`。

## B．并行试做

在同一条消息中启动全部 N 位子智能体<!-- fedflow:background -->，设置 `run_in_background: true`<!-- /fedflow -->。分别给出任务、共同依据的路径、独占输出路径，要求交付成果并简述考虑过的备选方案、放弃的方案及理由。

若一位参赛者没有产出，用其余 N−1 份继续，记录缺席者。

## C．交叉评审

等 B 阶段全部结束，再从角色配置的 `arena cross-judge pool` 启动一名只读评审<!-- fedflow:judges -->，默认依次为 `claude-opus-5-5-high-fast`、`gemini-4-neon-xhigh`<!-- /fedflow -->。评审与父模型必须来自不同供应商，<!-- fedflow:vendor -->此处 Fable 归 Claude，<!-- /fedflow -->选择首个不同供应商的条目。`auto` 或 `inherit-parent` 代表父模型。若未知父模型，使用第一个具体模型并说明未核验供应商。委派工具拒绝标识时先试同家族最近的有效标识，再试下一个符合条件的条目，仍不可用则跳过评审并说明。在你进行 D 阶段阅读时，评审按路径标识候选，逐项打分并推荐底稿。

## D．选择底稿

通读所有候选才做决定。逐项按标准评分，避免凭整体印象评判。若有交叉评审，核对双方结论。底稿一致可确认选择。有分歧说明一方存在偏见或标准含糊，读完双方理由再决定。

选择未来维护者最容易扩展且能守住不变量的版本。两者相当时按 [最小改动原则](../principle-laziness-protocol/SKILL.md) 优先选边界清楚或 API 更小的版本。

## E．整合

重新检查每份落选方案，通常每份只取一两处值得移植的设计。遵循 [重新审视原有设计](../principle-redesign-from-first-principles/SKILL.md)，亲手融入底稿，使整体遵循同一套思路。不要机械粘贴。

候选收敛到同一结构是强共识，注明后直接交付共同方案，无需移植。若差异悬殊，说明 A 阶段定义不够具体。重新界定并重跑，不要强行折中。

## F．验证

按 [用实际结果验收](../principle-prove-it-works/SKILL.md) 正常验证整合产物。发现竞赛遗漏的问题时，若 A 阶段定义有误就重定任务再跑，若某份候选已解决但未被吸收就回到 E 阶段。不能掩盖问题。

## 交付物

交付一份整合成果，附短说明。写明底稿及选择理由、交叉评审结论或 C 阶段跳过情况、每处吸收内容及来源、舍弃项和理由、共识或退出情况、验证结果。
