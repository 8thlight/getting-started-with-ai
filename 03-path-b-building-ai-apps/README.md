# Path B — Building AI Applications

This path is about building AI into what you ship — making it a functional component of a product or system, not just a tool in your development workflow.

That might mean a chatbot that answers questions about your product docs, a pipeline that classifies and routes support tickets, a code reviewer that runs on every PR, or an agent that monitors a system and takes action when something goes wrong. The underlying patterns are similar across all of these, even when the applications look very different.

---

## What this path covers

- **[What could I build?](./what-could-i-build.md)** — common AI application patterns with the concepts, components, and starting points for each
- **[API Basics](./api-basics.md)** — the shape of an API call, conversation history, and handling responses
- **[Chatbots 101](./chatbots-101.md)** — how they work, what makes them work well, when they're the right answer
- **[RAG and vectors](./rag-and-vectors.md)** — retrieval-augmented generation, embeddings, and vector databases
- **[MCP and tools](./mcp-and-tools.md)** — giving models access to external data and actions
- **[Agentic systems](./agentic-systems.md)** — multi-agent patterns, orchestration, LangGraph
- **[Structured output](./structured-output.md)** — getting reliable structured data back from a model
- **[Testing and evals](./testing-and-evals.md)** — contract tests, LLM-as-judge evals, regression suites, with a runnable harness
- **[Production concerns](./production.md)** — streaming, caching, costs, rate limits, error handling, monitoring
- **[Safety](./safety.md)** — prompt injection, data handling, output validation, and what to think about before you ship

---

## What to expect

Building AI applications uses familiar engineering patterns — APIs, data pipelines, tests, deployments — with a few new concerns layered on top. The model is a component in your system, not the whole system. How you connect it to data, how you handle its outputs, and how you keep it from doing things you don't want are the interesting problems.

The concepts — RAG, tool use, agents — outlast the tooling.

---

## Going deeper

Once you're comfortable with the core patterns, these docs from the [Approaches](../approaches/) section are directly relevant to production AI work:

- **[Context Engineering](../approaches/context-engineering.md)** — advanced strategies for managing what the model sees and when
- **[Harness Engineering](../approaches/harness-engineering.md)** — building reliable feedback infrastructure for agentic systems

---

## Before you start

If you haven't read through the [Glossary](../GLOSSARY.md) yet, do that first — the terminology gets used heavily here.

---

*Start with [API Basics](./api-basics.md) if you want to get hands-on immediately. Start with [What Could I Build?](./what-could-i-build.md) if you know you want to build something but aren't sure what. Start with [Chatbots 101](./chatbots-101.md) if you already know what you're building.*
