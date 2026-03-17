"""
Code Agent 主程序入口
"""
import sys
import io

# 设置标准输出编码为 UTF-8
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from agent import create_code_agent


def main():
    """
    主函数：处理用户对话循环
    """
    print("=" * 50)
    print("Code Agent 已启动 (基于 DeepSeek-V3)")
    print("=" * 50)
    print("输入 'quit' 或 'exit' 退出程序")
    print("=" * 50)

    # 创建 Agent
    agent = create_code_agent()
    print("Agent 创建成功! 开始对话吧...\n")

    # 对话历史
    chat_history = []

    while True:
        try:
            # 获取用户输入
            user_input = input("你: ").strip()

            # 检查退出命令
            if user_input.lower() in ['quit', 'exit']:
                print("\n再见!")
                break

            # 跳过空输入
            if not user_input:
                continue

            # 调用 Agent
            result = agent.invoke({
                "input": user_input,
                "chat_history": chat_history
            })

            # 获取响应
            response = result.get("output", "无响应")

            # 输出响应
            print(f"\nAgent: {response}\n")

        except KeyboardInterrupt:
            print("\n\n程序被中断，再见!")
            break
        except Exception as e:
            print(f"\n发生错误: {str(e)}")
            print("请重试...\n")


if __name__ == "__main__":
    main()