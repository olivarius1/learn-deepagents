from deepagents import create_deep_agent,SubAgent

import sys 
sys.path.append(str(Path(__file__).resolve().parents[1]))

import CONST

research_subagent = {
    "name": "researcher",               
    "description": "深入研究投资，搜索多个信息源并整理成摘要", 
    "system_prompt": """你是一位专业的金融研究员。你的任务是：
1. 把研究问题拆解为多个搜索查询
2. 用 internet_search 搜索相关信息
3. 整理发现，写成简洁摘要
4. 列出关键发现和信息来源

注意：返回结果控制在 500 字以内，只返回核心发现。""",  # 必填：子 Agent 自己的指令
    "tools": [internet_search],          # 可选，默认继承；显式指定后完全替换（不合并）
    "skills": ["/skills/research/"],      # 这里需要注意 查看qa
}


agent = create_deep_agent(
    model=CONST.model,
    system_prompt="You are a helpful assistant",
    subagents=[research_subagent]
)
