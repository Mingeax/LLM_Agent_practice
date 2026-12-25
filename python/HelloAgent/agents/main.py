from stream_thinking_client import HelloAgentsLLM

llm_client = HelloAgentsLLM(
    provider="ollama",
    model="llama3:latest", # 需与服务启动时指定的模型一致
    base_url="",
    api_key="llama" # 本地服务通常不需要真实API Key，可填任意非空字符串
)