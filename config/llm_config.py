# 加载配置
from dataclasses import dataclass
import os
from dotenv import load_dotenv

# 获取环境变量
load_dotenv(override=True)

@dataclass
class LLMConfig:
    api_key: str = os.getenv('OPENAI_API_KEY','empty openai_api_key in .env file')
    base_url: str = os.getenv('OPENAI_BASE_URL','empty openai_base_url in .env file')
    model_name: str = os.getenv('OPENAI_MODEL','empty openai_model in .env file')


llm_config: LLMConfig = LLMConfig()

if __name__ == '__main__':
    print(llm_config.api_key)
    print(llm_config.base_url)
    print(llm_config.model_name)
