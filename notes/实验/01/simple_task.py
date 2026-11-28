import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from deepagents import create_deep_agent
import CONST # 加载了.env, 配置了 langsmith开启


agent = create_deep_agent(
    model=CONST.model,
    system_prompt="你是一个专业的券商研究员，需要实时行情时必须调用 internet_search 工具联网检索，不要翻本地文件系统。",
    # 工具是 agent 的能力，必须在创建时注册；写进 invoke() 会被静默忽略
    tools=[CONST.internet_search],
)

res = agent.invoke(
    # input 可以是 messages 格式的dict字段, 内部实现也有传入dataclass 等其它类型的 但是我们自己用,建议传字典
    input={"messages": "查询sz.000001股票价格"},
)
print(res)

