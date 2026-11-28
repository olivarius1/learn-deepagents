from deepagents import create_deep_agent
from deepagents.profiles import register_harness_profile,HarnessProfile,GeneralPurposeSubagentProfile

register_harness_profile(
    key="", # 这里为什么要传入一个key 见QA
    profile=HarnessProfile(
        general_purpose_subagent=GeneralPurposeSubagentProfile(
            enabled=False,
        )
    )
)