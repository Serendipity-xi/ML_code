"""
文件操作工具模块
支持多文件协作的 Code Agent 工具集
"""
import os
from langchain_core.tools import tool


@tool
def list_files_recursive(path: str) -> str:
    """
    递归列出指定目录下的所有文件和子目录结构。

    用于了解项目的完整目录树，识别文件之间的组织关系。

    Args:
        path: 目录的绝对路径或相对路径

    Returns:
        目录树结构字符串，包含所有文件和文件夹
    """
    try:
        if not os.path.exists(path):
            return f"错误: 目录 '{path}' 不存在"

        if not os.path.isdir(path):
            return f"错误: '{path}' 不是一个目录"

        lines = []
        lines.append(f"目录结构: {path}")
        lines.append("=" * 50)

        for root, dirs, files in os.walk(path):
            # 计算缩进层级
            level = root.replace(path, '').count(os.sep)
            indent = "  " * level
            lines.append(f"{indent}[DIR] {os.path.basename(root)}/")

            # 显示文件
            sub_indent = "  " * (level + 1)
            for file in sorted(files):
                lines.append(f"{sub_indent}[FILE] {file}")

        return "\n".join(lines)

    except Exception as e:
        return f"列出目录时出错: {str(e)}"


@tool
def read_file(path: str) -> str:
    """
    读取指定路径文件的内容。

    用于查看单个文件的完整代码内容。

    Args:
        path: 文件的绝对路径或相对路径

    Returns:
        文件内容字符串，如果文件不存在则返回错误信息
    """
    try:
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        return f"文件: {path}\n{'-' * 50}\n{content}"
    except FileNotFoundError:
        return f"错误: 文件 '{path}' 不存在"
    except UnicodeDecodeError:
        return f"错误: 文件 '{path}' 不是文本文件或编码不支持"
    except Exception as e:
        return f"读取文件时出错: {str(e)}"


@tool
def write_file(path: str, content: str) -> str:
    """
    将内容写入指定路径的文件。

    如果文件不存在会自动创建，如果存在会覆盖原有内容。
    支持在一次任务中连续写入多个文件。

    Args:
        path: 文件的绝对路径或相对路径
        content: 要写入的完整内容

    Returns:
        操作结果信息
    """
    try:
        # 确保目录存在
        dir_path = os.path.dirname(path)
        if dir_path and not os.path.exists(dir_path):
            os.makedirs(dir_path, exist_ok=True)

        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"成功: 文件 '{path}' 已写入 {len(content)} 个字符"
    except Exception as e:
        return f"写入文件时出错: {str(e)}"


# 导出所有工具
ALL_TOOLS = [list_files_recursive, read_file, write_file]