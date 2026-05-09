from agents import Agent, Runner
from main import config

agent = Agent(
    name='General Agent',
    # String ko ek hi line mein kar diya gaya hai taake error na aaye
    instructions="You are a helpful assistant. Your task is to help the user with their queries."
)

result = Runner.run_sync(
    agent,
    # "Who is the founder of Pakistan?",
    "Answer the question based on your knowledge and provide a brief explanation.",
    run_config=config
)

print(result.final_output)