"""Work around OpenAI-compatible providers that occasionally return tool calls
with an empty ``name`` (e.g. DeepSeek-V4-Flash via SiliconFlow).

LangChain treats such a call as valid, so ``ToolNode`` rejects it with
"Error:  is not a valid tool ..." and the error message enters the history,
which makes the model repeat the same malformed format. This middleware
repairs the name right after the model call, before the tools node runs.
"""

from langchain.agents.middleware import AgentMiddleware, ModelResponse
from langchain_core.messages import AIMessage


def _infer_name(args: dict, tools: dict[str, set[str]]) -> str | None:
    keys = set(args)
    if not keys:
        return None
    # Both `task` and `start_async_task` accept {description, subagent_type}.
    # The system prompt asks for async delegation, so prefer that one.
    if "subagent_type" in keys and "description" in keys and "start_async_task" in tools:
        return "start_async_task"
    exact = [name for name, props in tools.items() if keys == props]
    if len(exact) == 1:
        return exact[0]
    subset = [name for name, props in tools.items() if keys <= props]
    if len(subset) == 1:
        return subset[0]
    return None


class RepairEmptyToolNameMiddleware(AgentMiddleware):
    """Fill in tool names when the provider returns an empty ``name``."""

    def wrap_model_call(self, request, handler):
        return self._repair(handler(request), request)

    async def awrap_model_call(self, request, handler):
        return self._repair(await handler(request), request)

    @staticmethod
    def _repair(response, request):
        tools: dict[str, set[str]] = {}
        for tool in request.tools:
            if isinstance(tool, dict):
                name = tool.get("name")
                params = tool.get("parameters") or {}
            else:
                name = getattr(tool, "name", None)
                params = getattr(tool, "args", {}) or {}
            if name and isinstance(params, dict):
                tools[name] = set((params.get("properties") or {}).keys())

        result = []
        changed = False
        for msg in response.result:
            if not isinstance(msg, AIMessage) or not msg.tool_calls:
                result.append(msg)
                continue
            inferred = [
                None if call.get("name") else _infer_name(call.get("args") or {}, tools)
                for call in msg.tool_calls
            ]
            if not any(inferred):
                result.append(msg)
                continue
            new_calls = [
                {**call, "name": name} if name else call
                for call, name in zip(msg.tool_calls, inferred)
            ]
            content = msg.content
            if isinstance(content, list):
                i = 0
                patched = []
                for block in content:
                    if isinstance(block, dict) and block.get("type") == "tool_call":
                        name = inferred[i] if i < len(inferred) else None
                        i += 1
                        if name:
                            block = {**block, "name": name}
                    patched.append(block)
                content = patched
            result.append(msg.model_copy(update={"content": content, "tool_calls": new_calls}))
            changed = True

        if not changed:
            return response
        return ModelResponse(result=result, structured_response=response.structured_response)
