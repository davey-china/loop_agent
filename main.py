
import logging
# 导入agentscope里面的智能体主体， 维护对话历史，调用模型
from agentscope.agent import Agent
# 消息封装
from agentscope.message import UserMsg

# 获取配置
from config.other_config import other_config
from infra.llm_client import llm_client



async def chat_loop(agent: Agent) -> None:
    """
    这里面是一个循环，一次对话就是一个循环
    应该在一次调用里面，还会存在多个agent自主判断的循环来完成一次任务
    """
    while True:
        try: # 先抓 暴力退出的 Ctrl+C 和 Ctrl+D
            text = input(other_config.prompt_prefix_input).strip()
        except (KeyboardInterrupt, EOFError):
            print('\n(已退出)')
            return

        if not text: # 空串要求继续输入
            continue
        if text.lower() in other_config.exit_words: # 和谐退出
            print('\n(已退出)')
            return

        try:
            reply = await agent.reply(UserMsg(name='user', content=text))
            # # 看一下reply是啥玩意
            # logging.info(f'看一下reply是啥玩意：{reply}')
            print(other_config.bot_name + ': ' + reply.get_text_content())
            exit_prompt = ','.join(other_config.exit_words) or ''
            print(f'(退出请输入：{exit_prompt})')
        except Exception as exc:
            print(f'[出错] {type(exc).__name__}: {exc}')


async def main() -> None:
    bot_name = other_config.bot_name
    agent = Agent(
        name=bot_name,
        system_prompt=( # 系统提示词
            f'你叫 {bot_name}, 是一个工作助手'
            '精简高效，不啰嗦。'
        ),
        model=llm_client
    )

    print(f'{bot_name} 已就位 （目前只能聊天）')
    await chat_loop(agent=agent)

if __name__ == '__main__':
    import asyncio
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('\n(已中断)')