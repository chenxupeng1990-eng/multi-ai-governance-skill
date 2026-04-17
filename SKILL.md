# Multi-AI Governance Skill

## Description
基于飞书生态的多AI协作治理工具，自动读取飞书群聊记录，按AI主体分类整理，识别任务状态，生成治理报告。解决多AI Agent协作时记录散落、难以追溯的问题。

## Parameters
| 参数名 | 类型 | 必填 | 描述 |
|--------|------|------|------|
| chat_id | string | 是 | 飞书群chat_id（oc_xxx格式）或群名 |
| days | number | 否 | 拉取天数，默认7 |
| output_format | string | 否 | 输出格式：doc（飞书文档）或 message（消息），默认doc |

## Examples

### Example 1: 整理群聊协作记录
```
整理"Team-Alpha"的协作记录，生成报告
```
调用工具：`feishu_chat action=search query="Team-Alpha"` 获取chat_id

### Example 2: 查看最近N天摘要
```
整理"Team-Alpha"最近14天的AI协作摘要
```
调用工具：`feishu_im_user_get_messages chat_id=xxx relative_time="last_14_days"`

### Example 3: 输出为消息
```
整理"Team-Alpha"的协作记录，输出为消息
```
调用工具：同上，output_format="message"

## Tools
- `feishu_chat` — 搜索群聊，获取chat_id
- `feishu_im_user_get_messages` — 拉取群聊消息
- `feishu_create_doc` — 创建治理报告文档
- `feishu_update_doc` — 写入整理后的内容

## Notes
- AI主体识别基于发送者名称，需在AI_NAMES中配置
- 任务状态识别基于关键词匹配
- 需要用户已授权飞书插件
