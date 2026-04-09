# Setup

## Claude in the browser

Go to [claude.ai](https://claude.ai) and sign in with your 8th Light Google account or the credentials from your Claude access request. This is your starting point for everything in the [first steps guide](../00-getting-oriented/first-steps.md).

---

## Claude Desktop

If you want Claude outside the browser — in your dock, with MCP support for connecting to local tools — download the desktop app at [claude.com/download](https://claude.com/download).

Sign in with the same credentials. The chat experience is identical to the browser. The meaningful difference is MCP support, which lets you connect Claude to your filesystem, GitHub, databases, and other local tools without writing code. See [mcp-and-tools.md](../03-path-b-building-ai-apps/mcp-and-tools.md) for how to set that up.

---

## Claude Code

Claude Code runs in your terminal and works directly against your codebase. You'll need a Claude Pro account — reach out to `software@8thlight.com` if you don't have one.

Install and authenticate following the [official Claude Code setup guide](https://docs.anthropic.com/en/docs/claude-code/getting-started). Run `claude doctor` if anything seems broken.

---

## Memory and context

Claude Code starts every session with a fresh context window — no memory of previous sessions unless you build it. Two things carry knowledge across sessions:

**CLAUDE.md files** — instructions you write that Claude reads at the start of every session. As you use Claude more, you'll notice you repeat the same preferences and context every time. CLAUDE.md makes those permanent so you don't have to. Good for coding conventions, architecture context, commands to know, and things to avoid.

**Auto memory** — notes Claude writes itself based on what it learns during sessions: build commands, debugging patterns, code style preferences. Lives at `~/.claude/projects/<project>/memory/` and builds up automatically over time.

### CLAUDE.md file levels

CLAUDE.md files work at multiple levels and stack on top of each other — more specific levels take precedence:

- **Global** (`~/.claude/CLAUDE.md`) — applies to every Claude Code session on your machine, regardless of project. Good for personal preferences: how you like code formatted, commit message style, things you always want Claude to avoid.
- **Project** (`./CLAUDE.md` in your repo root) — shared with your team via git. Good for project-specific conventions, build commands, architecture decisions, and PR checklist items.
- **Directory** (`./some-subdirectory/CLAUDE.md`) — applies only when Claude is working in that folder. Useful in monorepos where different parts of the codebase have different rules.
- **Personal project overrides** (`CLAUDE.local.md`) — same as project-level but gitignored, so it stays on your machine only.

A practical rule: if you'd want a teammate to have the same context, put it in the project-level file and commit it. If it's personal preference, it belongs in your global file.

### Setting up your CLAUDE.md

Run `/init` inside a Claude Code session to auto-generate a project-level CLAUDE.md based on your codebase. Or ask Claude to help you write one — describe your project and preferences and let it draft it. Either way, review it afterward.

Keep it under 200 lines. Longer files dilute adherence. Break detailed rules into separate files in `.claude/rules/` and reference them from the main file.

---

## MCP for Claude Code

Claude Code supports MCP servers too, not just Claude Desktop. See [mcp-and-tools.md](../03-path-b-building-ai-apps/mcp-and-tools.md) for available servers and setup.

---

## Hooks

Hooks are scripts that run automatically at specific points in a Claude Code session — before a tool call, after a response, on session start. They're how you add guardrails and automation without manual intervention.

A practical first hook: [claude-code-safety-net](https://github.com/kenryu42/claude-code-safety-net) catches destructive git and filesystem commands before they run. See the repo for current install instructions.

See the [Hooks entry in the glossary](../GLOSSARY.md#hooks-claude-code) for more on what hooks can do.

---

## What's next

Next: [how-to-prompt.md](./how-to-prompt.md) for prompting patterns, or [Path A](../02-path-a-assisted-development/README.md) to start using Claude Code on a real project.
