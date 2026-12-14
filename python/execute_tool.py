from typing import Any

from dotenv import load_dotenv

from tools import get_search_res

load_dotenv(override=True)


class ToolExecutor:
    """
    一个工具执行器，负责管理和执行工具。
    """

    def __init__(self):
        self.tools: dict[str, dict[str, Any]] = {}

    def registerTool(self, name: str, desc: str, func: callable):
        if name in self.tools:
            print(f"警告:工具 '{name}' 已存在，将被覆盖。")
        self.tools[name] = {"description": desc, "func": func}
        print(f"工具 '{name}' 注册成功。")

    def getTool(self, name: str) -> callable:
        return self.tools.get(name, {}).get("func")

    def getAvailableTools(self) -> str:
        """
        获取所有可用工具的格式化描述字符串。
        """
        return "\n".join(
            [f"- {name}: {info['description']}" for name, info in self.tools.items()]
        )


# --- 工具初始化与使用示例 ---
if __name__ == "__main__":
    toolExecutor = ToolExecutor()

    # 注册搜索工具
    search_description = "一个网页搜索引擎。当你需要回答关于时事、事实以及在你的知识库中找不到的信息时，应使用此工具。"
    toolExecutor.registerTool("Search", search_description, get_search_res)

    # 打印可用的工具
    print("\n--- 可用的工具: ---")
    print(toolExecutor.getAvailableTools())

    # 智能体的Action调用，这次问一个实时性的问题
    print("\n--- 执行 Action: Search['英伟达最新的GPU型号是什么'] ---")
    tool_name = "Search"
    tool_input = "英伟达最新的GPU型号是什么"

    tool_function = toolExecutor.getTool(tool_name)
    if tool_function:
        observation = tool_function(tool_input)
        print("--- 观察 (Observation): ---")
        print(observation)
    else:
        print(f"错误:未找到名为 '{tool_name}' 的工具。")
