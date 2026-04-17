# Setup: pip install . (from this dir) — see ./README.md
# export ANTHROPIC_API_KEY=...
# python agent.py

import ast, operator
from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic
from langchain_core.tools import tool

# Restrict the calculator to AST nodes for arithmetic only — never run untrusted input as code.
_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.USub: operator.neg}
def _calc(node):
    if isinstance(node, ast.Constant): return node.value
    if isinstance(node, ast.BinOp): return _OPS[type(node.op)](_calc(node.left), _calc(node.right))
    if isinstance(node, ast.UnaryOp): return _OPS[type(node.op)](_calc(node.operand))
    raise ValueError("unsupported")

@tool
def calculate(expression: str) -> str:
    """Evaluate a basic arithmetic expression like '12 * (3 + 4)'."""
    try:
        return str(_calc(ast.parse(expression, mode="eval").body))
    except Exception as e:
        return f"error: {e}"

@tool
def search(query: str) -> str:
    """Search a tiny fake knowledge base. Returns one fact."""
    facts = {
        "population of portland oregon": "Portland, Oregon has a population of approximately 635000.",
        "population of austin texas": "Austin, Texas has a population of approximately 975000.",
    }
    for k, v in facts.items():
        if all(word in query.lower() for word in k.split()):
            return v
    return "No results."

agent = create_agent(
    model=ChatAnthropic(model="claude-sonnet-4-6"),
    tools=[calculate, search],
)

prompt = "What's the combined population of Portland Oregon and Austin Texas? Use the tools."
result = agent.invoke(
    {"messages": [("user", prompt)]},
    config={"recursion_limit": 10},
)
for msg in result["messages"]:
    print(f"--- {msg.__class__.__name__} ---")
    print(getattr(msg, "content", "") or getattr(msg, "tool_calls", ""))
    print()
