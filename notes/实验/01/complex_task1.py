import CONST  # 加载了.env, 配置了 langsmith开启
from deepagents import create_deep_agent
import sys
from pathlib import Path

from langchain.agents.middleware import TodoListMiddleware

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


agent = create_deep_agent(
    model=CONST.model,
    system_prompt="你是一个专业的券商研究员，需要实时行情时必须调用 internet_search 工具联网检索，不要翻本地文件系统。",
    # 工具是 agent 的能力，必须在创建时注册；写进 invoke() 会被静默忽略
    tools=[CONST.internet_search],
    middleware=[TodoListMiddleware()],  # 显式启用
)

res = agent.invoke(
    input={"messages": "调研sz.000001是否具有建仓1/10的价值,从股息率,自由现金流,同行业估值多个角度研究"},
)
print(res)


# 任务不够复杂? 没有观察到todos ? ==> v0.7 需要显示启用 否则没有任务规划

"""
[
  {
    "type": "text",
    "text": "我已收集到充分的数据。让我更新任务状态并完成分析。"
  },
  {
    "type": "tool_call",
    "id": "01a222846d643fff401b65ba6f1021fc",
    "name": "write_todos",
    "args": {
      "todos": [
        {
          "content": "收集平安银行(000001)实时股价、市值、股息率数据",
          "status": "completed"
        },
        {
          "content": "研究平安银行财务数据(每股收益、净资产、ROE、自由现金流能力)",
          "status": "completed"
        },
        {
          "content": "对比同行业银行估值(PB/PE)及平安银行估值位置",
          "status": "completed"
        },
        {
          "content": "综合分析是否具备建仓1/10价值的投资判断",
          "status": "in_progress"
        }
      ]
    }
  }
]
"""
"""
Updated todo list to [{'content': '收集平安银行(000001)实时股价、市值、股息率数据', 'status': 'completed'}, 
{'content': '研究平安银行财务数据(每股收益、净资产、ROE、自由现金流能力)', 'status': 'completed'},
 {'content': '对比同行业银行估值(PB/PE)及平安银行估值位置', 'status': 'completed'},
  {'content': '综合分析是否具备建仓1/10价值的投资判断', 'status': 'in_progress'}]

"""
