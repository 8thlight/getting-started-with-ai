# Setup: pip install . (from this dir) — see ./README.md
# export ANTHROPIC_API_KEY=...
# python chatbot.py
# (swap model to claude-haiku-4-5 for cheaper iteration)

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import START, StateGraph, MessagesState

SYSTEM = "You are a concise, friendly assistant. If you don't know, say so."

model = ChatAnthropic(model="claude-sonnet-4-6")

def chat(state: MessagesState):
    messages = [SystemMessage(content=SYSTEM)] + state["messages"]
    return {"messages": [model.invoke(messages)]}

graph = StateGraph(MessagesState)
graph.add_node("chat", chat)
graph.add_edge(START, "chat")
app = graph.compile(checkpointer=MemorySaver())

config = {"configurable": {"thread_id": "cli"}}

print("Chat with the model. Ctrl-C to exit.\n")
while True:
    user = input("you: ").strip()
    if not user:
        continue
    out = app.invoke({"messages": [HumanMessage(content=user)]}, config=config)
    print(f"bot: {out['messages'][-1].content}\n")
