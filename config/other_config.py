# 加载配置
from dataclasses import dataclass
import os
from dotenv import load_dotenv

# 获取环境变量
load_dotenv(override=True)

@dataclass
class OtherConfig:
    prompt_prefix_input: str = os.getenv('PROMPT_PREFIX_INPUT','')
    exit_words: tuple[str, ...] = tuple(
        item.strip() for item in os.getenv('EXIT_WORDS','*').split(',') if item.strip()
    )
    bot_name: str = os.getenv('BOT_NAME','bot')
    


other_config: OtherConfig = OtherConfig()

if __name__ == '__main__':
    print(other_config.exit_words)
    print(other_config.prompt_prefix_input)
    print(other_config.bot_name)

