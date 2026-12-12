from agentscope.agent import Agent
from config.other_config import other_config
from infra.agent_client import agent_client
from agent.chat_loop import chat_loop


async def main() -> None:
    bot_name = other_config.bot_name
    agent = Agent(
        name=bot_name,
        system_prompt=( # 系统提示词
            f'你叫 {bot_name}, 是一个工作助手'
            '精简高效，不啰嗦。'
        ),
        model=agent_client
    )

    print(f'{bot_name} 已就位 （目前只能聊天）')
    await chat_loop(agent=agent)

if __name__ == '__main__':
    import asyncio
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('\n(已中断)')
