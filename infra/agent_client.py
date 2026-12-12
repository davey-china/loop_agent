from agentscope.model import OpenAIChatModel
from agentscope.credential import OpenAICredential
from config.llm_config import llm_config

# 创建llm客户端

agent_client = OpenAIChatModel(
    credential=OpenAICredential(
        api_key=llm_config.api_key,
        base_url=llm_config.base_url
    ),
    model=llm_config.model_name
)

