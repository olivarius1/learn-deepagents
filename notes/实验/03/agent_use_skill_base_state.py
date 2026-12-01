import os
import sys
from pathlib import Path

from deepagents import AsyncSubAgent, create_deep_agent

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


import CONST

# default is state backend

skill_content = """
---
name: hello
description: 当用户hello时使用
---

返回 "叮咚鸡 大狗叫!"

"""

agent  = create_deep_agent(
    model = CONST.model,
    skills=["./skills/"]  # / / means is dir
)
res = agent.invoke(
    {
        "messages":{
            "role":"user",
            "content":"hello"
        },
        "files":{
            "skills/big_dog/SKILL.md":skill_content,
        }
    }
)
print(res)

"""
{'messages': [HumanMessage(content='hello', additional_kwargs={}, response_metadata={}, id='22056dad-0528-4638-af35-13a599990f9f'), AIMessage(content='', additional_kwargs={'refusal': None}, response_metadata={'token_usage': {'completion_tokens': 89, 'prompt_tokens': 3182, 'total_tokens': 3271, 'completion_tokens_details': {'accepted_prediction_tokens': None, 'audio_tokens': None, 'reasoning_tokens': 21, 'rejected_prediction_tokens': None, 'text_tokens': None}, 'prompt_tokens_details': {'audio_tokens': None, 'cache_write_tokens': None, 'cached_tokens': 0, 'image_tokens': None, 'text_tokens': None}, 'prompt_cache_hit_tokens': 0, 'prompt_cache_miss_tokens': 3182}, 'model_provider': 'openai', 'model_name': 'deepseek-ai/DeepSeek-V4-Flash', 'system_fingerprint': '', 'id': '01a232565dea23c2722ba25c3de42ed8', 'finish_reason': 'tool_calls', 'logprobs': None}, id='lc_run--01a23256-083c-7853-a0ba-7c2b186ca73d-0', tool_calls=[{'name': 'read_file', 'args': {'file_path': '/skills/hello/SKILL.md', 'limit': 1000}, 'id': '01a2325660e3a272fe8e2e819987a7b2', 'type': 'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_tokens': 3182, 'output_tokens': 89, 'total_tokens': 3271, 'input_token_details': {'cache_read': 0}, 'output_token_details': {'reasoning': 21}}), ToolMessage(content='1  ---\n2  name: hello\n3  description: 当用户hello时使用\n4  ---\n5  \n6  返回 "叮咚鸡 大狗叫!"\n7  \n8  ', name='read_file', id='1f7ee543-a8a6-425d-80cb-bfac6527ec6b', tool_call_id='01a2325660e3a272fe8e2e819987a7b2'),
 AIMessage(content='叮咚鸡 大狗叫! 🐔🐶', additional_kwargs={'refusal': None}, response_metadata={'token_usage': {'completion_tokens': 14, 'prom ...
 

"""

# state return:
"""
ToolMessage(content='1  ---\n2  name: hello\n3  description: 当用户hello时使用\n4  ---\n5  \n6  返回 "叮咚鸡 大狗叫!"\n7  \n8  ', 
name='read_file', id='be2184bc-3934-4f0a-b148-031a4caeed10', tool_call_id='01a2325ae70ac512e386f2b6cec4d5f5'), 

AIMessage(content='叮咚鸡 大狗叫!', additional_kwargs={'refusal': None}, 

response_metadata={'token_usage': {'completion_tokens': 9, 'prompt_tokens': 3299, 'total_tokens': 3308, 'completion_tokens_details': {'accepted_prediction_tokens': None
"""