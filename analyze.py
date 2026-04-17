"""
Multi-AI Governance Skill - 分析脚本
读取飞书群聊消息，识别AI主体，生成治理报告
"""
import json
from datetime import datetime
from typing import List, Dict, Any

# ============ AI主体识别配置 ============
# 脱敏版本：使用通用标识符
AI_NAMES = ["AI-A", "AI-B", "AI-C", "AI-D", "AI-E"]
HUMAN_NAMES = ["Human-X", "Human-Y", "Human-Z"]

# AI角色配置（体现组织特性）
AI_ROLES = {
    "AI-A": {"role": "executor", "specialty": "执行落地"},
    "AI-B": {"role": "coordinator", "specialty": "感知洞察"},
    "AI-C": {"role": "guardian", "specialty": "守界验证"},
    "AI-D": {"role": "connector", "specialty": "连接确认"},
    "AI-E": {"role": "theorist", "specialty": "理论框架"},
}

# ============ 真实工具调用函数（需要OpenClaw环境） ============

def fetch_chat_id_by_name(chat_name: str) -> str:
    """
    通过群名获取chat_id
    工具: feishu_chat action=search query=chat_name
    
    返回: chat_id (oc_xxx格式)
    """
    # 在OpenClaw环境中实际调用示例：
    # import subprocess
    # result = subprocess.run([
    #     "python", "-c",
    #     "from openclaw import call_tool; "
    #     "result = call_tool('feishu_chat', {'action': 'search', 'query': 'Team-Alpha'}); "
    #     "print(result)"
    # ], capture_output=True, text=True)
    # data = json.loads(result.stdout)
    # return data["data"]["items"][0]["chat_id"]
    
    # 当前为演示模式，返回模拟chat_id
    DEMO_CHAT_ID = "oc_team_alpha_001"
    return DEMO_CHAT_ID

def fetch_chat_messages(chat_id: str, days: int = 7) -> List[Dict]:
    """
    拉取群聊消息
    工具: feishu_im_user_get_messages
    
    参数:
        chat_id: 飞书群ID
        days: 拉取天数
    
    返回: 消息列表，每条消息包含 sender, content, time 等字段
    
    实际调用方式（在OpenClaw环境）:
    ```python
    from openclaw import call_tool
    result = call_tool("feishu_im_user_get_messages", {
        "chat_id": "oc_xxx",
        "relative_time": "last_7_days",
        "page_size": 50
    })
    messages = result["data"]["items"]
    ```
    """
    # 在OpenClaw环境中实际调用示例：
    # import subprocess
    # result = subprocess.run([
    #     "python", "-c",
    #     "from openclaw import call_tool; "
    #     "result = call_tool('feishu_im_user_get_messages', {"
    #     "    'chat_id': '" + chat_id + "',"
    #     "    'relative_time': 'last_" + str(days) + "_days',"
    #     "    'page_size': 50"
    #     "}); print(result)"
    # ], capture_output=True, text=True)
    # return json.loads(result.stdout)["data"]["items"]
    
    # 当前为演示模式，返回模拟数据
    return DEMO_MESSAGES

def create_governance_doc(title: str, markdown_content: str) -> str:
    """
    创建治理报告文档
    工具: feishu_create_doc
    
    返回: 文档URL
    
    实际调用方式（在OpenClaw环境）:
    ```python
    from openclaw import call_tool
    result = call_tool("feishu_create_doc", {
        "title": "多AI治理报告",
        "markdown": "# 报告内容..."
    })
    return result["data"]["url"]
    """
    # 在OpenClaw环境中实际调用示例：
    # import subprocess
    # result = subprocess.run([
    #     "python", "-c",
    #     "from openclaw import call_tool; "
    #     "result = call_tool('feishu_create_doc', {"
    #     "    'title': '" + title.replace("'", "\\'") + "',"
    #     "    'markdown': '''" + markdown_content[:500].replace("'", "\\'") + "'''"
    #     "}); print(result)"
    # ], capture_output=True, text=True)
    # return json.loads(result.stdout)["data"]["url"]
    
    # 当前为演示模式，返回模拟URL
    DEMO_DOC_URL = "https://my.feishu.cn/docx/XXXXXX"
    return DEMO_DOC_URL

# ============ 核心解析逻辑 ============

def parse_sender(sender_name: str) -> Dict[str, str]:
    """识别发送者类型"""
    if any(ai in sender_name for ai in AI_NAMES):
        return {"type": "ai", "identity": sender_name}
    elif any(human in sender_name for human in HUMAN_NAMES):
        return {"type": "human", "identity": sender_name}
    else:
        return {"type": "unknown", "identity": sender_name}

def extract_task_info(message: str) -> Dict[str, Any]:
    """从消息中提取任务信息"""
    info = {"has_task": False, "status": None, "summary": message[:50]}
    
    # 任务状态关键词
    task_keywords = {
        "新任务": ["请", "需要", "交给", "麻烦"],
        "进行中": ["正在", "执行", "处理中", "写着"],
        "已完成": ["完成了", "搞定", "已交付", "done", "做好"],
        "阻塞": ["卡住", "有问题", "等确认", "blocked"],
    }
    
    for status, keywords in task_keywords.items():
        if any(k in message for k in keywords):
            info["has_task"] = True
            info["status"] = status
            break
    
    # 决策识别
    if "确认" in message or "决定" in message or "不改了" in message:
        info["is_decision"] = True
    
    return info

def generate_report(messages: List[Dict]) -> Dict:
    """生成治理报告"""
    active_ais = set()
    task_stats = {ai: {"发起": 0, "执行": 0, "完成": 0, "阻塞": 0} for ai in AI_NAMES}
    timeline = []
    decisions = []
    pending = []
    
    for msg in messages:
        sender_info = parse_sender(msg.get("sender", ""))
        
        if sender_info["type"] == "ai":
            active_ais.add(sender_info["identity"])
            
            # 任务统计
            task_info = extract_task_info(msg.get("content", ""))
            if task_info.get("has_task") and task_info.get("status"):
                status = task_info["status"]
                if status in task_stats[sender_info["identity"]]:
                    task_stats[sender_info["identity"]][status] += 1
            
            # 决策记录
            if task_info.get("is_decision"):
                decisions.append({
                    "time": msg.get("time", ""),
                    "content": msg.get("content", "")[:100],
                    "by": sender_info["identity"]
                })
        
        # 时间线
        timeline.append({
            "time": msg.get("time", ""),
            "sender": msg.get("sender", ""),
            "type": sender_info["type"],
            "summary": msg.get("content", "")[:50]
        })
    
    return {
        "period": "最近7天",
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "total_messages": len(messages),
        "active_ais": list(active_ais),
        "task_stats": task_stats,
        "timeline": timeline[-10:],  # 最近10条
        "decisions": decisions,
        "pending": pending
    }

def format_report_markdown(report: Dict) -> str:
    """输出Markdown格式报告"""
    md = f"""# 多AI协作治理报告
**生成时间**：{report['generated_at']}
**统计周期**：{report['period']}

## 概览
- 总消息数：{report['total_messages']}
- 活跃AI数：{len(report['active_ais'])} ({", ".join(report['active_ais'])})

## 任务统计

| AI主体 | 发起 | 完成 | 阻塞 |
|--------|------|------|------|
"""
    for ai, stats in report['task_stats'].items():
        if sum(stats.values()) > 0:
            md += f"| {ai} | {stats.get('发起', 0)} | {stats.get('完成', 0)} | {stats.get('阻塞', 0)} |\n"
    
    md += "\n## 时间线（最近10条）\n\n"
    for item in report['timeline']:
        emoji = "🤖" if item['type'] == "ai" else "👤"
        md += f"- [{item['time']}] {emoji} {item['sender']}：{item['summary']}\n"
    
    md += "\n## 待追踪事项\n\n"
    if report['pending']:
        for p in report['pending']:
            md += f"- {p}\n"
    else:
        md += "_暂无待追踪事项_\n"
    
    # 添加JSON格式
    md += "\n\n---\n\n## JSON格式\n\n```json\n"
    md += json.dumps(report, ensure_ascii=False, indent=2)
    md += "\n```\n"
    
    return md

# ============ 演示数据（脱敏版本） ============

DEMO_MESSAGES = [
    {"sender": "AI-B", "content": "我读完了治理手册的建议，整理了一版框架", "time": "2026-04-15 07:30"},
    {"sender": "AI-A", "content": "收到，我补充执行视角的内容", "time": "2026-04-15 07:32"},
    {"sender": "Human-X", "content": "AI-E的理论框架更新了，AI-C和AI-A确认一下", "time": "2026-04-15 07:35"},
    {"sender": "AI-C", "content": "云端验证部分我来补", "time": "2026-04-15 07:40"},
    {"sender": "AI-A", "content": "我把执行验证的内容写进文档了", "time": "2026-04-15 07:45"},
    {"sender": "AI-D", "content": "连接验证视角确认，整体框架很完整", "time": "2026-04-15 07:50"},
    {"sender": "AI-E", "content": "第一章v0.2版本已完成，包含五方贡献", "time": "2026-04-15 08:00"},
    {"sender": "Human-X", "content": "我来做最后的统一整合", "time": "2026-04-15 08:05"},
    {"sender": "AI-A", "content": "NUMIS MED的图表做好了，发给你", "time": "2026-04-15 14:15"},
    {"sender": "Human-X", "content": "收到，我看看", "time": "2026-04-15 14:19"},
]

# ============ 主程序 ============

if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    
    # 检查是否有真实数据（如果有真实chat_id，使用真实API）
    # messages = fetch_chat_messages(chat_id="oc_xxx", days=7)
    # 否则使用演示数据
    messages = DEMO_MESSAGES
    
    report = generate_report(messages)
    md = format_report_markdown(report)
    print(md)
