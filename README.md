# agent-toolkit

跨 Agent 共用的个人工具库。

| 目录 | 内容 |
| --- | --- |
| skills/ | 共用 Skill 源码，每个 Skill 独立一个目录 |
| agents/ | 共用角色指令 |
| rules/ | 共用常驻规则 |
| integrations/codex/ | Codex 专用配置与模板 |
| integrations/claude/ | Claude Code 专用配置与模板 |
| integrations/opencode/ | OpenCode 专用配置与模板 |
| evals/ | A/B 测试版本、用例和评分标准 |

当前为初始目录结构。各客户端的全局安装入口、安装脚本、插件注册与配置生成待实现。

在公共目录维护源码。客户端专用格式放入对应 integrations 目录。
凭据通过客户端的凭据管理或环境变量提供。
