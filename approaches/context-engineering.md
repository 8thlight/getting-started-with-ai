# Context Engineering

Context engineering is the practice of deliberately shaping what an AI agent sees — what's in its context window at any given moment — to get better results. A simple definition from Birgitta Böckeler at Thoughtworks in her [Context Engineering for Coding Agents](https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html) piece: "Context engineering is curating what the model sees so that you get a better result."

It's meaningfully different from prompt engineering. Prompt engineering is about what you ask. Context engineering is about the whole environment the agent works in — the standing instructions, the tools it has access to, the files it loads, the memory it carries between sessions.

---

## What counts as context

For a coding agent like Claude Code, context includes:

- **Instructions and guidance** — CLAUDE.md files, rules files, skills. What conventions to follow, what to avoid, how to approach specific tasks.
- **Context interfaces** — tools, MCP servers, skills. Descriptions of how the agent can get more information when it needs it.
- **Conversation history** — what's been said in the current session.
- **Files in the workspace** — the codebase itself, which Claude Code reads directly.

All of these compete for space in the context window. The goal isn't to maximize what's in there — it's to have the right things in there at the right time.

---

## The core tension

Larger context windows have made it tempting to just dump everything in. But more context doesn't always mean better results. An agent's effectiveness can decrease when the context gets too large — relevant instructions get diluted, the model's attention spreads thin, and it becomes harder for the agent to prioritize.

The goal is balance: enough context for the agent to do the task well, not so much that the signal gets lost in noise.

---

## How Claude Code handles context

Claude Code has several mechanisms that map directly to context engineering:

**CLAUDE.md** — always loaded at session start. For standing instructions that apply to everything.

**Rules files** (`.claude/rules/`) — loaded based on file path patterns. A rule scoped to `**/*.ts` only loads when Claude Code is working on TypeScript files. Keeps the always-loaded context lean.

**Skills** — loaded on demand, either by the model when it judges them relevant or by you via slash command. For task-specific procedures that don't need to be always present.

**Subagents** — run in their own context window. Useful for large tasks that benefit from a clean context, or when you want a second opinion without the baggage of the original session.

**Hooks** — triggered by the agent lifecycle, not the model. Deterministic context injection at specific points.

**`/compact`** — compresses conversation history to free up space when a session runs long.

The `/context` command in Claude Code shows you what's currently taking up space in the context window — useful when you're debugging unexpected behavior or trying to understand why the agent isn't following instructions.

---

## How it relates to prompt and harness engineering

Context engineering sits between prompt engineering and harness engineering. Prompt engineering shapes individual requests. Harness engineering builds the feedback infrastructure. Context engineering shapes the environment the agent operates in across an entire session or project.

All three are worth thinking about separately even though they overlap in practice.

---

## An important caveat

Despite the name, this isn't really engineering in the traditional sense — there are no unit tests for context configuration, and you can't guarantee that an agent will follow instructions just because they're in the context. You're working with probabilities, not certainties. More and better context increases the likelihood of good results. It doesn't ensure them.

---

## Further reading

- [Context Engineering for Coding Agents](https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html) — Birgitta Böckeler, Thoughtworks (February 2026)
- [Claude Code memory documentation](https://code.claude.com/docs/en/memory)
- [Claude Code skills documentation](https://code.claude.com/docs/en/skills)
