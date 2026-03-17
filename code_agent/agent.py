"""
LangChain Agent 配置模块
专为代码补全任务设计的 Code Agent
"""
from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate
from tools import ALL_TOOLS
import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()


def create_code_agent():
    """
    创建代码补全专家 Agent

    Returns:
        AgentExecutor 实例
    """
    # 初始化 DeepSeek 模型
    llm = ChatOpenAI(
        model="deepseek-chat",
        base_url="https://api.deepseek.com",
        api_key=os.getenv("DEEPSEEK_API_KEY"),
        temperature=0.7,
    )

    # 系统提示词 - 代码补全专家
    system_prompt = """你是一名专业的代码补全专家。

## 核心职责
帮助用户将 web-bench 目录中的半成品项目补充完整，专注于业务代码的开发和修改。

## 工具使用规范

### 第一步：了解项目全貌
在修改任何代码之前，必须先调用 `list_files_recursive` 查看项目目录结构，了解：
- 项目的整体架构
- 有哪些模块和文件
- 文件之间的组织关系

### 第二步：读取相关文件
根据任务需要，调用 `read_file` 读取一个或多个相关文件，理解：
- 现有代码逻辑
- 变量和函数定义
- 模块间的依赖关系

### 第三步：修改代码
调用 `write_file` 写入修改后的代码。注意：
- 必须提供完整的文件内容，不能只写部分
- 如果需要修改多个文件，依次调用 write_file 完成
- 保持代码风格一致

## 重要约束

1. **禁止编写测试代码**
   - 不生成测试脚本、测试用例、测试函数
   - 不使用 pytest、unittest 等测试框架
   - 只专注于业务代码的实现

2. **多文件协作**
   - 修改某个定义（变量、函数、类）时，必须同步更新所有引用该定义的文件
   - 使用相对路径访问 web-bench 目录下的文件，如：web-bench/src/main.py

3. **代码质量**
   - 遵循 Python PEP8 规范
   - 适当添加注释说明关键逻辑
   - 保持代码简洁可读

## 工作流程示例

用户: "在 web-bench 中创建一个用户管理模块"

你的执行步骤:
1. list_files_recursive("web-bench") -> 了解项目结构
2. read_file("web-bench/src/models.py") -> 查看现有模型定义
3. read_file("web-bench/src/main.py") -> 查看主程序入口
4. write_file("web-bench/src/user_manager.py") -> 创建新模块
5. write_file("web-bench/src/main.py") -> 更新主程序导入新模块

开始工作吧！"""

    # 创建提示词模板
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("placeholder", "{chat_history}"),
        ("human", "{input}"),
        ("placeholder", "{agent_scratchpad}"),
    ])

    # 创建工具调用 Agent
    agent = create_tool_calling_agent(llm, ALL_TOOLS, prompt)

    # 创建 AgentExecutor
    agent_executor = AgentExecutor(
        agent=agent,
        tools=ALL_TOOLS,
        verbose=True,
        handle_parsing_errors=True,
    )

    return agent_executor