# Chatbots 101

A chatbot is an interface where a user asks questions or gives instructions in natural language and gets a response. At the simplest level, that's a call to a model API. What makes chatbots work — and what makes them tricky — is everything built around that call: what context the model has, how conversation history is managed, what it's connected to, and what guardrails are in place.

---

## The basic anatomy

Every chatbot has the same core pieces:

**A system prompt** — instructions that shape how the model behaves across the whole conversation. This is where you define the persona, set constraints, specify the output format, and inject any standing context the model needs. It's set at the start of every conversation.

**Conversation history** — the back-and-forth so far. You pass this to the model on every turn so it can maintain context. The model has no memory between API calls — conversation history is yours to manage.

**The user message** — what the user just said.

**The model response** — what comes back.

Most of the work is in what you put in the system prompt, what you add to the context around user messages, and how you handle the response before it reaches the user.

---

## What makes them work well

**A focused system prompt.** A system prompt that tries to do everything tends to do nothing well. The more specific you are about what the chatbot is for, what it should and shouldn't do, and how it should respond, the more consistent the behavior.

**The right context at query time.** A model can only work with what it sees. If your chatbot needs to answer questions about your product, your docs need to be in the context — either statically in the system prompt for small, stable content, or retrieved dynamically via RAG for large or frequently updated content.

**Managing conversation history.** History grows with every turn and eventually hits the context window limit. You need a strategy: truncate older messages, summarize periodically, or use a sliding window. What you choose affects both cost and coherence.

**Knowing what it can't do.** A chatbot that tries to answer questions outside its knowledge will hallucinate. Explicitly instructing the model to say "I don't know" or "that's outside what I can help with" — and testing that it actually does — is more useful than one that always produces an answer.

---

## When a chatbot is the right answer

Chatbots work well when the interaction is genuinely conversational — the user might ask follow-ups, refine their request, or explore. They work especially well when you have a well-defined body of knowledge to ground responses in.

They're often the wrong answer when the user just needs to find something (search works better), when the task has fixed inputs and outputs (a form or API is more reliable), or when you need guaranteed accuracy — chatbots can and do get things wrong.

---

## Before you ship

A few things worth sorting out before putting a chatbot in front of users:

- **What happens when it's wrong?** It will be. How will users know, and what can they do?
- **What's the fallback?** If the model is unavailable or returns something unusable, what does the user see?
- **What are you logging?** Conversation logs are how you find out what's going wrong in production.
- **What data are you sending to the API?** User messages go to the model provider's systems. Make sure that's acceptable for your use case and your users.

Read [safety.md](./safety.md) before you deploy.

---

## Further reading

- [Anthropic API documentation](https://docs.anthropic.com) — messages API, system prompts, conversation structure
- [Anthropic prompt engineering guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)

## What's next

If your chatbot needs to answer questions from a specific body of content, the next step is RAG. Head to [rag-and-vectors.md](./rag-and-vectors.md).
