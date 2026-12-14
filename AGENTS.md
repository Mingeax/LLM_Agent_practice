# AGENTS.md — 项目说明

## 项目概述

这是一个 **Python Agent（智能体）练习项目**，实现了一个基于 ReAct 架构的旅行助手 Agent。用户输入一个请求（如"帮我查北京今天的天气并推荐景点"），Agent 会自主思考、调用工具、循环迭代，最终给出答案。

## 技术栈

| 类别 | 技术 |
|---|---|
| Python | ≥ 3.13 |
| 依赖管理 | **uv** |
| LLM 调用 | OpenAI Compatible API |
| 搜索工具 | Tavily Search API |
| 天气工具 | wttr.in 免费 API |
| 代码检查 | Ruff |
| 环境变量 | python-dotenv |

## 项目结构

```
LLM_Agent_practice/
├── python/
│   ├── actLoop.py          # Agent 主循环（Think-Act-Observe 循环）
│   ├── client.py           # LLM 客户端封装（OpenAICompatibleClient）
│   ├── prompts.py          # 系统提示词（SYSTEM_PROMPT）
│   ├── tools.py            # 工具注册表
│   ├── getWeather.py       # 工具实现（天气查询 + 景点推荐）
│   ├── main.py             # Zhipu AI 测试脚本
│   ├── pyproject.toml      # 项目配置 & 依赖声明
│   ├── uv.lock             # 依赖锁定文件
│   ├── .env                # **本地密钥配置（不提交）**
│   ├── .env.example        # 密钥配置模板（提交到 git）
│   └── README.md            # 说明文档
└── .gitignore
```

## 核心架构：ReAct 循环

Agent 采用 **ReAct（Reasoning + Acting）** 模式，每一轮循环包含：

```
Thought:  LLM 思考下一步该做什么
Action:   执行具体操作（调用工具 / 结束任务）
Observation: 工具返回结果
```

循环最多执行 5 次，直到 LLM 输出 `Finish[最终答案]` 结束。

### 可用工具

| 工具 | 参数 | 说明 |
|---|---|---|
| `get_weather(city)` | city: 城市名 | 调用 wttr.in 获取实时天气 |
| `get_attraction(city, weather)` | city: 城市, weather: 天气 | 调用 Tavily 搜索景点推荐 |

## 快速开始

### 1. 安装 uv

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# 或用 Homebrew
brew install uv
```

### 2. 克隆项目并安装依赖

```bash
cd python

# 创建虚拟环境并安装所有依赖
uv sync
```

### 3. 配置环境变量

```bash
# 复制模板
cp .env.example .env

# 编辑 .env，填入真实密钥
```

`.env` 需要配置以下内容：

```env
# LLM 配置（必填）
API_KEY=你的LLM API Key
BASE_URL=你的LLM接口地址
MODEL_ID=你的模型名称

# Tavily 搜索（景点推荐功能需要）
TAVILY_API_KEY=你的Tavily API Key

# Zhipu AI（main.py 测试需要）
ZAI_API_KEY=你的Zhipu API Key
```

### 4. 运行 Agent

```bash
uv run python actLoop.py
```

运行示例：
```
用户输入: 你好，请帮我查询一下今天北京的天气，然后根据天气推荐一个合适的旅游景点。
========================================
--- 循环 1 ---
模型输出:
Thought: 用户想知道北京今天的天气...
Action: get_weather(city="北京")
...
--- 循环 2 ---
模型输出:
Thought: 已获得天气信息...
Action: get_attraction(city="北京", weather="晴")
...
--- 循环 3 ---
模型输出:
Thought: 已获取所有信息...
Action: Finish[北京今天晴，气温25摄氏度，推荐去故宫...]
任务完成，最终答案: 北京今天晴，气温25摄氏度...
```

## 开发指南

### 安装/添加依赖

```bash
# 添加运行时依赖
uv add package_name

# 添加开发依赖
uv add --dev package_name

# 同步环境（根据 pyproject.toml 和 uv.lock）
uv sync
```

### 代码检查

```bash
# 运行 Ruff 检查
uv run ruff check .

# 自动修复
uv run ruff check --fix .

# 格式化代码
uv run ruff format .
```

### 添加新工具

在 `getWeather.py`（或新建文件）中添加函数：

```python
def my_new_tool(param: str) -> str:
    """工具描述，LLM 会根据描述决定何时调用"""
    return f"结果: {param}"
```

然后在 `tools.py` 中注册：

```python
from your_module import my_new_tool

available_tools = {
    "get_weather": get_weather,
    "get_attraction": get_attraction,
    "my_new_tool": my_new_tool,  # 新增
}
```

最后在 `prompts.py` 的 `AGENT_SYSTEM_PROMPT` 中更新工具描述。

## 环境变量说明

| 变量 | 用途 | 获取方式 |
|---|---|---|
| `API_KEY` | LLM 服务密钥 | 各 LLM 服务商控制台 |
| `BASE_URL` | LLM 接口地址 | 各 LLM 服务商文档 |
| `MODEL_ID` | 模型名称 | 各 LLM 服务商文档 |
| `TAVILY_API_KEY` | Tavily 搜索密钥 | [tavily.com](https://tavily.com) 免费注册 |
| `ZAI_API_KEY` | Zhipu AI 密钥 | [open.bigmodel.cn](https://open.bigmodel.cn) |

## 注意事项

- `.env` 文件**切勿提交**，已在 `.gitignore` 中排除
- Agent 循环上限为 5 次，可在 `actLoop.py` 中调整
- 天气 API（wttr.in）无需注册即可使用
- 建议使用 Python 3.13+

## License

MIT
