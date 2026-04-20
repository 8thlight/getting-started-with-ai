# Chatbots 101

A chatbot is an interface where a user asks questions or gives instructions in natural language and gets a response. At the simplest level, that's a call to a model API. What makes chatbots work — and what makes them tricky — is everything built around that call: what context the model has, how conversation history is managed, what it's connected to, and what guardrails are in place.

> Inline code snippets are pseudocode — meant to illustrate the concept, not to run as-is. For real runnable Python, see the [A starter you can run](#a-starter-you-can-run) section below.

---

## The basic anatomy

Every chatbot has the same core pieces:

**A system prompt** — instructions that shape how the model behaves across the whole conversation. This is where you define the persona, set constraints, specify the output format, and inject any standing context the model needs. It's set at the start of every conversation.

**Conversation history** — the back-and-forth so far. You pass this to the model on every turn so it can maintain context. The model has no memory between API calls — conversation history is yours to manage. In practice, this means storing previous messages (in memory, a database, or a file) and including them in each new request so the model knows what was already said.

To see how a multi-turn conversation flows, here's a simple example:

> **User:** What's your return policy?
>
> **Assistant:** We accept returns within 30 days of purchase for any unused item in its original packaging. To start a return, visit the Orders section of your account.
>
> **User:** What if I don't have the original packaging?
>
> **Assistant:** If you no longer have the original packaging, please reach out to our support team directly — they can review your situation and let you know what options are available.

The second response only makes sense because the model has access to the first exchange. That history is what you're responsible for storing and passing back on each turn.

**The user message** — what the user just said.

**The model response** — what comes back.

Most of the work is in what you put in the system prompt, what you add to the context around user messages, and how you handle the response before it reaches the user.

Here's what that looks like in code:

```
messages = [
  { role: "user", content: "What's your return policy?" },
  { role: "assistant", content: "We accept returns within 30 days..." },
  { role: "user", content: "What if I don't have the original packaging?" }
]

response = call_api(system: "You are a support assistant for Acme Co.", messages: messages)
// response.content[0].text → "If you no longer have the original packaging..."
```

For a full walkthrough of the API call structure, see [API Basics](./api-basics.md).

---

## What makes them work well

**A focused system prompt.** A system prompt that tries to do everything tends to do nothing well. The more specific you are about what the chatbot is for, what it should and shouldn't do, and how it should respond, the more consistent the behavior.

**The right context at query time.** A model can only work with what it sees. If your chatbot needs to answer questions about your product, your docs need to be in the context — either statically in the system prompt for small, stable content, or retrieved dynamically via RAG for large or frequently updated content.

**Managing conversation history.** History grows with every turn and eventually hits the context window limit. You need a strategy: truncate older messages, summarize periodically, or use a sliding window. What you choose affects both cost and coherence.

**Knowing what it can't do.** A chatbot that tries to answer questions outside its knowledge will hallucinate. Explicitly instructing the model to say "I don't know" or "that's outside what I can help with" — and testing that it actually does — is more useful than one that always produces an answer.

---

## When a chatbot is the right answer

Chatbots suit conversational interactions with a grounded knowledge base. Avoid them when search, a form, or guaranteed accuracy is what the user actually needs. If the user needs guaranteed accuracy (like a calculator) or a structured form (like a checkout flow), a deterministic solution is better than a chatbot.

---

## Before you ship

Before putting a chatbot in front of users:

- **What happens when it's wrong?** It will be. How will users know, and what can they do?
- **What's the fallback?** If the model is unavailable or returns something unusable, what does the user see?
- **What are you logging?** Conversation logs are how you find out what's going wrong in production.
- **What data are you sending to the API?** User messages go to the model provider's systems. Make sure that's acceptable for your use case and your users.

Read [Safety](./safety.md) before you deploy.

---

## A starter you can run

A minimal multi-turn chatbot. ~25 lines, one file. Setup is at the top. Or run it directly: [`starters/chatbot.py`](./starters/chatbot.py).

```python
# pip install langgraph langchain-anthropic
# export ANTHROPIC_API_KEY=...
# python chatbot_starter.py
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
```

**What it shows:** A LangGraph chat loop with conversation history managed by `MemorySaver`. Run it, tell it your name, then ask what your name is — it remembers.

**What it doesn't:** Persistence across processes, streaming, retries, or the fact that the underlying Anthropic API is stateless. LangGraph's checkpointer is sending the full message list back on every turn — see [Anthropic's messages API docs](https://docs.anthropic.com/en/api/messages) if you want to roll your own.

**Try next:** Change `SYSTEM` to a different persona and re-run. Or swap `MemorySaver` for `SqliteSaver` so history survives restarts.

---

## Further reading

- [API Basics](./api-basics.md) — the shape of a request, conversation history, and handling responses
- [Anthropic API documentation](https://platform.claude.com/docs) — messages API, system prompts, conversation structure
- [Anthropic prompt engineering guide](https://platform.claude.com/docs/en/docs/build-with-claude/prompt-engineering/overview)

---

## What's next

If your chatbot needs to answer questions from a specific body of content, the next step is RAG. Head to [RAG and Vectors](./rag-and-vectors.md).
