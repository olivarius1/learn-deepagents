# 没有配置搜索tools时, model逻辑需要调用搜索,会怎么办

AI: 通过ls glob 查看代码内没有可以用的资源,给出了输出:查询说明

我当前的工作环境中没有接入实时的股票行情数据系统，因此无法直接获取 sz.000001（平安银行）的实时股价。
增加了TavilyClient 提供联网搜索能力后,可以正常查询到价格

# 没有看到todo_list的使用

v0.7 之后需要显示启用,传入middleware
即便开了,也不一定会用到,运行时,模型自身会决定是否调用write_todos
影响因素: 任务复杂度(完成需要的步骤), 模型能力和训练偏好,提示词和上下文(prompt引导), task planning 对于强模型是非必须的,而弱模型更容易丢失主线,todo list就可以作为一个有效补偿机制,另外,如果前端需要展示进度,适合启用todo_list

开了这个,token消耗和agent执行时间大概会变长, 这也是为什么这个版本给它去掉. 
参考:https://www.chengjungao.cn/deepagents-07

# agent 里指定的skill路径是什么路径
不是当前开发环境或者部署环境上的文件系统路径,而是agent挂载的backend内部的相对(虚拟路径)
## 默认情况（StateBackend，内存虚拟文件系统）
    如果没有显式传入 backend，或者使用的是默认的内存 StateBackend，Agent 根本看不到本地电脑的真实硬盘。

    此时 "/skills/main/" 是内存虚拟文件系统里的路径。

    必须先通过 files 参数（在调用 agent.invoke({"messages": ..., "files": {...}}) 时）或者通过 Agent 的 write_file 工具，把包含 SKILL.md 的文件提前注入到这个虚拟目录（例如 "/skills/main/my-skill/SKILL.md"）中，Agent 才能读取到。

## 本地磁盘挂载（FilesystemBackend）
    from deepagents.backends import FilesystemBackend

    agent = create_deep_agent(
        model="google_genai:gemini-3.1-pro-preview",
        backend=FilesystemBackend(root_dir="/Users/yourname/my-agent-project"),
        skills=["/skills/main/"],
        subagents=[research_subagent],  # 自动共用同一个 FilesystemBackend，直接读取本地 skills/research/
    )

# 速记 subagent 不继承哪些
skill, response_format, middleware,system_prompt
技能,返回,中间件,系统提示词

# 禁用general_purpose subagent 为什么要传入一个key

是因为在 Deep Agents 框架里，“是否开启默认子 Agent”这一行为规则是绑定在“模型配置（Harness Profile）”上的。
跟模型相关,Deep Agents 内部维护了一个全局字典（注册表），用来存放不同模型的默认行为配置.
字典的键（key）："openai:zai-org/GLM-5.2" ,所以如果主agent 用的不是这个模型, 禁用也不生效.
所以实际上key 应该对应配置subagent时传入的模型,而这个值缺省是主agent的
