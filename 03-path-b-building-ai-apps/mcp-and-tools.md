# MCP and Tools

Tool use is what turns a model from something that generates text into something that can take action. Instead of answering a question about your calendar, a model with tool use can read your calendar. Instead of describing how to create a GitHub issue, it can create one.

MCP (Model Context Protocol) is the open standard that makes this composable. Rather than building custom integrations for every tool, MCP gives you a consistent way to connect models to external data sources and services.

---

## Tool use

When a model has tools available, it can decide to call them as part of generating a response. The flow looks like this:

1. You define what tools are available and what they do
2. The model receives a user message along with the tool definitions
3. If the model decides a tool is needed, it returns a tool call instead of a text response
4. Your code executes the tool call and returns the result
5. The model uses the result to continue

Here's a concrete example using a weather tool:

1. **User asks:** "Do I need an umbrella in Chicago today?"
2. **Model decides** it needs current weather data and calls `get_weather(city="Chicago")`
3. **Your code** calls the weather API and gets back `{"condition": "rain", "temp": 58}`
4. **Result goes back** to the model along with the original question
5. **Model responds:** "Yes, bring an umbrella — it's raining in Chicago and 58°F."

The model decides when tools are needed and what arguments to pass. Your code executes them.

Tools can be anything with a well-defined interface: database queries, API calls, file reads, calculations, web searches. The key constraint is that they need to be describable — the model needs a clear description of what a tool does and what parameters it takes to decide when and how to use it.

Tool use works in any application you build with the API — it is not limited to Claude Desktop or any specific interface. You define tools in your code and include them in your API calls.

---

## MCP

MCP is a protocol that standardizes how models connect to tools and data sources. Instead of writing a custom integration every time you want to connect a model to a new service, you use an MCP server — a small program that exposes a service's capabilities in a format any MCP-compatible model can use.

Think of an MCP server as a translator: it speaks MCP on one side and talks to a specific service on the other. Instead of writing custom integration code for every AI model you use, you build the translator once and any MCP-compatible model can use it.

**Reusability** — MCP servers built for one tool work with any MCP-compatible model or agent. You build once, use anywhere.

**Ecosystem** — there's a growing library of pre-built MCP servers for common services: GitHub, Slack, databases, filesystems, Jira, Google Drive, and more. You often don't have to build from scratch.

**Composability** — you can give a model access to multiple MCP servers simultaneously, letting it pull from different sources as needed in a single session.

---

## Claude Desktop and MCP

Claude Desktop has built-in MCP support, which makes it a useful tool even for people who aren't building applications. You can connect it to your filesystem, GitHub, databases, or any other MCP server and work with real data directly from the chat interface.

This is meaningfully different from copy-pasting content into a chat window. The model can navigate, read, and write to connected systems without you acting as the intermediary.

Setup involves pointing Claude Desktop at one or more MCP servers in its configuration. Most servers have straightforward setup instructions. The [Anthropic MCP documentation](https://platform.claude.com/docs/en/docs/mcp) covers the details.

---

## Building with MCP

If you're building an application, MCP lets you expose your own data and services to a model without custom integration code for each model you want to support. You build an MCP server for your system once, and it works with any MCP-compatible client.

Common patterns:

**Database access** — wrap your database in an MCP server and a model can query it directly to answer questions, generate reports, or check state before taking action.

**Internal tooling** — wrapping internal APIs as MCP servers lets agents interact with your systems the same way humans do through GUIs.

**Cross-service workflows** — an agent with access to multiple MCP servers (GitHub + Jira + Slack, for example) can coordinate across systems in a single workflow.

---

## When tool use is the right pattern

Tool use makes sense when:
- The task requires information the model doesn't have and can't be given statically
- The task requires taking an action in an external system
- The information changes frequently enough that pre-loading it would be stale

It adds complexity — tool definitions, execution, error handling, and results. Try a well-grounded prompt or RAG pipeline first.

---

## A starter you can run

A minimal tool-use loop with one toy tool. ~25 lines, one file. Setup is at the top. Or run it directly: [`starters/tools.py`](./starters/tools.py).

```python
# pip install langgraph langchain langchain-anthropic
# export ANTHROPIC_API_KEY=...
# python tools_starter.py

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
```

**What it shows:** The model decides on its own to call `get_weather`, the tool runs, the result is fed back, and the model writes a final answer. The full message trace is printed so you can see the loop.

**What it doesn't:** A real MCP server, multiple tools, structured output validation, retries when the tool errors, or anything resembling production guardrails. `create_agent` hides the routing graph — see [LangGraph's tool-calling docs](https://langchain-ai.github.io/langgraph/) if you want to build it manually.

**Try next:** Add a second tool (e.g. `get_forecast(city, days)`) and ask a question that requires both. Or break `get_weather` to raise an exception and see what the agent does.

## Further reading

- [Anthropic tool use documentation](https://platform.claude.com/docs/en/docs/build-with-claude/tool-use)
- [MCP documentation](https://modelcontextprotocol.io)
- [MCP server registry](https://github.com/modelcontextprotocol/servers) — pre-built servers for common services

## What's next

Once tools are in place, the next step is thinking about how to orchestrate multiple tools and agents working together. Head to [Agentic Systems](./agentic-systems.md).
