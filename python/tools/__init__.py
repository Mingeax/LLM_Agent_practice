from .serp import get_search_res
from .tavily import get_attraction
from .weather import get_weather

# 将所有工具函数放入一个字典，方便后续调用
available_tools = {
    "get_weather": get_weather,
    "get_attraction": get_attraction,
    "get_search_res": get_search_res,
}
