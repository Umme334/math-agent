from agents import Agent
from my_config.gemini_config import MODEL
from my_tool.math_tools import plus, multiply, subtract, divide


agent = Agent(
    name="Mathagent",
    instructions="you are helpfull math assistant.",
    model=MODEL,
    tools=[plus, multiply, subtract, divide]
)

