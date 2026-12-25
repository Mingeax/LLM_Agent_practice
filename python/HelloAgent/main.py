from dotenv import load_dotenv

from HelloAgent.my_llm import MyLLM


def main() -> None:
    # 加载环境变量
    load_dotenv()

    # 实例化我们重写的客户端，并指定 provider
    llm = MyLLM(provider="ollama")
    print("llm: ", llm)
    # 准备消息
    messages = [{"role": "user", "content": "你好，请介绍一下你自己。"}]

    response_stream = llm.think(messages)

    print("Response:")

    for chunk in response_stream:
        # chunk在my_llm库中已经打印过一遍，这里只需要pass即可
        # print(chunk, end="", flush=True)
        pass


if __name__ == "__main__":
    main()
