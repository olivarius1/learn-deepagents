import asyncio

from langgraph.graph import END,START, MessagesState, StateGraph

async def slow_research(state: MessagesState):
    last_input = state['messages'][-1].content if state.get('messages') else "No task"
    await asyncio.sleep(30)
    return {
        "messages": [
            {
                "role":"ai",
                "content":(
                    "[fin after 30s ]\\n"
                    f"latest input {last_input}\\n"
                )
            }
        ]
    }

builder  = StateGraph(MessagesState)
builder.add_node("slow_research", slow_research)
builder.add_edge(START, "slow_research", )
builder.add_edge("slow_research", END)
# 图 START -> slow_research -> END
graph = builder.compile()

