# Agentic Systems

An agent is a model that takes a sequence of actions to accomplish a goal rather than responding to a single prompt. It observes, decides, acts, observes the result, and continues until the task is done or it needs human input.

To make this concrete: an agent might read your calendar, check meeting room availability, book a room, and send an invite — all without asking you at each step. You give it the goal; it figures out the steps.

A single agent with tools is the simplest version of this. Multi-agent systems — where multiple specialized agents coordinate, hand off work, or run in parallel — are more complex but handle problems that don't fit in a single context window or require different capabilities for different parts of the task.

---

## The agent loop

Every agentic system, regardless of complexity, runs on the same basic loop:

1. **Observe** — the agent receives input: a task, a tool result, a message from another agent
2. **Decide** — the model reasons about what to do next
3. **Act** — it takes an action: calls a tool, generates output, delegates to a subagent, or asks for human input
4. **Repeat** — until the task is complete or a stopping condition is met

What varies is what the agent can observe, what actions it can take, and how much autonomy it has between human checkpoints.

---

## Single-agent vs. multi-agent

**Single agent** — one model, one context window, one set of tools. Good for tasks that fit in a single session: write this code, review this PR, summarize this document, execute this workflow.

**Multi-agent** — multiple models working together. Useful when:
- The task is too large for a single context window
- Different parts of the task require different specializations or tools
- You want parallel execution — multiple agents working simultaneously on different pieces
- You want a second opinion — a reviewer agent checking the work of an implementer agent

Multi-agent systems add moving parts. Start with a single agent and move to multi-agent when you have a specific reason — more context than fits in one window, parallel execution, or specialized roles.

---

## Orchestration patterns

**Sequential** — agents hand off to each other in a chain. Agent A produces output, Agent B refines it, Agent C validates it. Simple, predictable, easy to debug.

**Parallel** — multiple agents work on different parts of a problem simultaneously. Faster, but requires merging outputs and handling conflicts.

**Hierarchical** — an orchestrator agent breaks a task into subtasks and delegates to specialized subagents. The orchestrator manages the overall goal; subagents handle execution.

**Supervisor** — a reviewer agent checks the work of worker agents before results are accepted. Adds a quality gate without requiring human review of every step.

If you're not sure which pattern to use, start with sequential. It's the easiest to reason about and debug. Reach for parallel only when you have independent tasks that can genuinely run at the same time, and hierarchical only when you have clearly distinct domains that benefit from specialized subagents.

---

## LangGraph

LangGraph is a library for building multi-agent workflows as graphs. Each node is a step or agent; edges define how control flows between them. It gives you explicit control over the workflow structure — useful when you need conditional logic, loops, or fine-grained control over how agents hand off to each other.

It's most valuable for complex, stateful workflows where you need to manage what happens when an agent fails, when to retry, and when to escalate to a human. For simpler cases, direct API calls or a lighter orchestration approach often works better.

See the [LangGraph documentation](https://langchain-ai.github.io/langgraph/) and [LangChain Academy](https://academy.langchain.com) for hands-on learning.

---

## Human-in-the-loop

Human-in-the-loop means pausing the agent at key moments to get approval before continuing — important when mistakes are expensive or irreversible. Rather than letting an agent run to completion on its own, you build in checkpoints where a person can review what's about to happen and confirm or redirect.

Fully autonomous agents are appealing but need careful design. The more consequential the actions an agent can take, the more important human checkpoints become.

A few patterns for keeping humans appropriately involved:

**Approval gates** — the agent pauses and presents a plan or action for human approval before proceeding. Good for irreversible or high-stakes actions.

**Interrupt conditions** — define specific conditions that cause the agent to stop and ask: uncertainty above a threshold, unexpected input, actions outside a defined scope.

**Async review** — the agent completes the task and queues results for human review before they take effect. Good for batch workflows where latency isn't critical.

The right balance depends on the consequences of mistakes and how well you trust the agent's behavior for a given task. Agents you've run many times on well-understood tasks can operate with more autonomy than new agents on novel problems.

---

## Observability

Agentic systems fail in ways that are hard to see. Unlike a traditional API call that succeeds or fails, an agent can take many steps, each introducing new possibilities for error — and errors can compound across steps before anything obviously breaks.

Logging every tool call, every model response, and every handoff between agents is not optional. You need to be able to trace what happened, in what order, and why. This also makes it possible to identify where in a workflow things went wrong, rather than just seeing that the final output was bad.

---

> **Level up:** Superpowers supports parallel subagent workflows with git worktree isolation — multiple agents working simultaneously without interfering with each other. See the `dispatching-parallel-agents` and `using-git-worktrees` skills once you're comfortable with single-agent workflows. Details in [skills-and-workflows.md](../02-path-a-assisted-development/skills-and-workflows.md).

## Further reading

- [Anthropic multi-agent documentation](https://platform.claude.com/docs/en/docs/build-with-claude/tool-use/multi-agent-orchestration)
- [LangGraph documentation](https://langchain-ai.github.io/langgraph/)
- [LangChain Academy](https://academy.langchain.com) — free courses on agents and LangGraph
- O'Reilly: *Building Applications with AI Agents* and *AI Agents: The Definitive Guide* — available via 8th Light's O'Reilly subscription

## What's next

Before you deploy any agentic system, read [safety.md](./safety.md).
