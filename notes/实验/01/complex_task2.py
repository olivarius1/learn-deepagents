import sys
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from deepagents import create_deep_agent
import CONST # 加载了.env, 配置了 langsmith开启


agent = create_deep_agent(
    model=CONST.model,
    system_prompt="You are a helpful assistant",
    # 工具是 agent 的能力，必须在创建时注册；写进 invoke() 会被静默忽略
    # tools=[CONST.internet_search],
    middleware=[TodoListMiddleware()], # 显式启用
)

res = agent.invoke(
        {"messages": [{"role": "user", "content": "帮我调研 DeepAgents 的技术架构，对比三个竞品，写一份 3000 字的分析报告。"}]}
)
print(res)

