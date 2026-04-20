# Setup: pip install . (from this dir) — see ./README.md
# export ANTHROPIC_API_KEY=...
# python tools.py

from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic
from langchain_core.tools import tool

@tool
def get_weather(city: str) -> str:
    """Return current weather for a city. City name is case-insensitive."""
    fake = {"portland": "62F and drizzling", "austin": "88F and sunny", "chicago": "41F and windy"}
    return fake.get(city.lower(), f"No data for {city}.")

agent = create_agent(
    model=ChatAnthropic(model="claude-sonnet-4-6"),
    tools=[get_weather],
)

result = agent.invoke({"messages": [("user", "Should I bring a jacket if I'm going to Chicago today?")]})
for msg in result["messages"]:
    role = msg.__class__.__name__
    content = getattr(msg, "content", "") or getattr(msg, "tool_calls", "")
    print(f"--- {role} ---\n{content}\n")
