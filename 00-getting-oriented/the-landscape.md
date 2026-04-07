# The Landscape

A quick orientation to how the pieces fit together.

---

## What an LLM actually is

An LLM (Large Language Model) is a model trained on a large corpus of text to predict what comes next in a sequence. The surprising part is that useful behavior — reasoning, code generation, summarization, conversation — emerges from doing that one task at enormous scale.

As a developer, the mental model that matters is this: **you're working with a stateless function.** You send in a context window — your prompt, conversation history, any files or instructions you've included — and you get back a completion. There's no memory between calls unless you build it. There's no understanding in the human sense, just very good pattern completion over a very large training set.

The practical implication: the richer and more grounded your input, the better your output. Garbage in, garbage out still applies.

---

## The three modes of working with AI

Most of what you'll do with AI fits into one of three modes:

**Chat** — You talk to the model directly through an interface like claude.ai, Claude Desktop, or ChatGPT. Good for one-off questions, drafting, brainstorming, analyzing documents, and exploring ideas. Low friction, immediate.

**Code agent** — You run Claude Code in your terminal and give it tasks against your actual codebase. It can read files, run commands, write and edit code, and iterate. This is where AI starts to feel like a collaborator rather than a search engine.

**API / building** — You call the model programmatically and build it into a product or workflow. This is how you make AI do something for your users — a chatbot, a document analyzer, a code reviewer, anything that runs without a human in the loop.

These aren't mutually exclusive — chat for day-to-day work, Claude Code for development, and the API when building something. You'll likely use all three at different points.

---

## How the tools layer

Here's how everything relates:

```
Foundation
└── LLM (the model itself — Claude, GPT-4, Gemini, Llama, etc.)

Interfaces
├── Claude (chat interface — claude.ai, Claude Desktop, mobile)
└── Claude Code (terminal agent — works directly in your codebase)

Extensions
└── MCP (Model Context Protocol)
    └── Connects Claude to external tools and data sources
        (filesystem, GitHub, databases, Slack, etc.)

Frameworks (for building AI applications)
├── LangChain (abstractions for LLM-powered apps)
└── LangGraph (multi-agent workflow orchestration)

Your application
└── Built on top of any of the above
```

Worth noting:

- **The concepts here aren't Claude-specific.** This guide is Claude-first because it's 8th Light's primary tool, but the same ideas apply across models. Open source models like Llama and Mistral sit at the same layer and are worth knowing about, especially when data residency matters.
- **MCP is what makes Claude Desktop more than a chat interface.** Without it, Claude Desktop is a capable chat client — file uploads, Projects, and all the standard Claude features. With it, Claude can reach into your actual environment: filesystem, GitHub, databases, Slack.
- **You don't need LangChain to build with AI.** Many useful applications are just direct API calls with good prompts. LangChain and LangGraph are useful when your workflows get complex enough to need orchestration.

---

## Where agents fit

An agent is a model that takes a sequence of actions to accomplish a goal rather than responding to a single prompt. Claude Code is an agent. A multi-step pipeline that researches, drafts, and publishes content is an agent. A system that monitors your codebase for issues and opens PRs is an agent.

Agents introduce a concern that chat doesn't have: **they can take actions with real consequences.** A bad prompt in a chat window gives you a bad response. A bad prompt to an agent with write access to your repo might delete something. Set them up with that in mind — the more an agent can do, the more it matters to scope what it's allowed to do.

This is why things like CLAUDE.md files, hooks, and harness engineering exist. They're the infrastructure that makes agentic workflows reliable rather than risky.

---

## Which path is yours?

Two broad things you might want to do with AI as a developer:

**Use AI while you work** — You want to write better code faster, get unstuck more easily, and stop context-switching to Google. Start with [Path A — AI-Assisted Development](../02-path-a-assisted-development/README.md).

**Build something with AI** — You want to ship a feature or product that uses AI as a component: a chatbot, a RAG system, an automated workflow, an agentic pipeline. Start with [Path B — Building AI Applications](../03-path-b-building-ai-apps/README.md).

Most people start with Path A and move into Path B as they get comfortable. At some point, knowing both will serve you well.

---

*Ready to take a first concrete step? Head to [first-steps.md](./first-steps.md).*
