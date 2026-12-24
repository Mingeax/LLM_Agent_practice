import os

from openai import OpenAI

from stream_thinking_client import HelloAgentsLLM


class MyLLM(HelloAgentsLLM):
    def __init__(
        self,
        model: str | None = None,
        api_key: str | None = None,
        base_url: str | None = None,
        provider: str | None = "auto",
        **kwargs,
    ):
        # 检查provider是否为我们想处理的'modelscope'
        if provider == "modelscope":
            print("正在使用自定义的 ModelScope Provider")
            self.provider = "modelscope"

            # 解析 ModelScope 的凭证
            self.api_key = api_key or os.getenv("MODELSCOPE_API_KEY")
            self.base_url = base_url or "https://api-inference.modelscope.cn/v1/"

            # 验证凭证是否存在
            if not self.api_key:
                raise ValueError(
                    "ModelScope API key not found. Please set MODELSCOPE_API_KEY environment variable."
                )

            # 设置默认模型和其他参数
            self.model = (
                model or os.getenv("LLM_MODEL_ID") or "Qwen/Qwen2.5-VL-72B-Instruct"
            )
            self.temperature = kwargs.get("temperature", 0.7)
            self.max_tokens = kwargs.get("max_tokens")
            self.timeout = kwargs.get("timeout", 60)

            # 父类的 think() 读取的是 self.client, 属性名必须一致
            self.client = OpenAI(
                api_key=self.api_key, base_url=self.base_url, timeout=self.timeout
            )

        else:
            # 如果不是 modelscope, 交给父类处理
            # 注意父类签名是 camelCase: apiKey / baseUrl, 且没有 provider 参数
            super().__init__(
                model=model,
                apiKey=api_key,
                baseUrl=base_url,
                timeout=kwargs.get("timeout"),
            )
