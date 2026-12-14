import os

import requests
from serpapi import SerpApiClient
from serpapi.serp_api_client_exception import SerpApiClientException


def get_search_res(query: str) -> str:
    """
    一个基于SerpApi的实战网页搜索引擎工具。
    它会智能地解析搜索结果，优先返回直接答案或知识图谱信息。
    """
    print(f"🔍 正在执行 [SerpApi] 网页搜索: {query}")
    try:
        api_key = os.getenv("SERPAPI_API_KEY")
        if not api_key:
            return "错误:SERPAPI_API_KEY 未在 .env 文件中配置。"

        params = {
            "engine": "google",
            "q": query,
            "api_key": api_key,
            "gl": "cn",  # 国家代码
            "hl": "zh-cn",  # 语言代码
        }

        client = SerpApiClient(params)
        results = client.get_dict()

        # 智能解析:优先寻找最直接的答案

        if "answer_box_list" in results:
            return "\n".join(results["answer_box_list"])

        # Google的答案摘要框
        if "answer_box" in results and "answer" in results["answer_box"]:
            return results["answer_box"]["answer"]

        # 知识图谱
        if "knowledge_graph" in results and "description" in results["knowledge_graph"]:
            return results["knowledge_graph"]["description"]
        if results.get("organic_results"):
            # 如果没有直接答案，则返回前三个有机结果的摘要
            snippets = [
                f"[{i + 1}] {res.get('title', '')}\n{res.get('snippet', '')}"
                for i, res in enumerate(results["organic_results"][:3])
            ]
            return "\n\n".join(snippets)

        return f"对不起，没有找到关于 '{query}' 的信息。"

    except (SerpApiClientException, requests.exceptions.RequestException) as e:
        return f"搜索时发生错误: {type(e).__name__}: {e}"
