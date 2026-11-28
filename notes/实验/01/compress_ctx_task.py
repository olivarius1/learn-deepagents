import os
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain.agents.middleware import TodoListMiddleware
from deepagents.backends import StateBackend
from deepagents.middleware import FilesystemMiddleware, SummarizationMiddleware

# 1. 初始化模型时显式声明 profile
model = ChatOpenAI(
    model="zai-org/GLM-5.2",
    api_key=os.environ["SILICONFLOW_API_KEY"],
    base_url="https://api.siliconflow.cn/v1",
    profile={
        "max_input_tokens": 128000,  # 手动指定模型最大输入窗口（按实际模型参数填写）
    },
)

backend = StateBackend()

# 2. 中间件即可正常使用 fraction 比例触发
agent = create_agent(
    model=model,
    tools=[],
    middleware=[
        TodoListMiddleware(),
        FilesystemMiddleware(backend=backend),
        SummarizationMiddleware(
            model=model,
            backend=backend,
            trigger=("fraction", 0.85),  # 此时会自动读取 profile 中的 128000，在 ~108,800 tokens 时触发摘要
            keep=("messages", 20),
        ),
    ],
)
