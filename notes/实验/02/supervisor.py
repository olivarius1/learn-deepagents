import os
import sys
from pathlib import Path

from deepagents import AsyncSubAgent, create_deep_agent

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


import CONST
from fix_tool_name import RepairEmptyToolNameMiddleware

graph = create_deep_agent(
    model=CONST.model,
    middleware=[RepairEmptyToolNameMiddleware()],
    system_prompt=(
        "你是异步任务调度代理。当用户要求执行耗时任务时,"
        "调用 start_async_task 委托给 researcher,"
        "然后【只回复返回的任务 ID 并立即结束】,"
        "不要承诺任务完成后自动汇报。"
        "只有当用户明确询问进度或结果时,才调用 check_async_task 查询。"
        ),
    subagents=[
            AsyncSubAgent(
                name="researcher",
                description=(
                    "用于任何长时间运行的后台研究或异步演示任务。该代理在返回前故意休眠，以便容易观察异步行为。"
                ),
                graph_id="researcher", # json 里的graph
            )
        ]

)