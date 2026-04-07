# Further Reading

Articles, repos, and other resources worth knowing about. Organized by topic.

---

## AI-assisted development

**[Harness Engineering for Coding Agent Users](https://martinfowler.com/articles/harness-engineering.html)** — Birgitta Böckeler, Thoughtworks (April 2026)
The definitive piece on building feedback infrastructure for coding agents. Covers guides vs. sensors, computational vs. inferential controls, harness templates, and the role of the human in steering the system.

**[OpenAI Harness Engineering](https://openai.com/index/harness-engineering/)**
How OpenAI's team built their harness: layered architecture enforced by custom linters and structural tests, recurring sweeps that scan for drift, and their conclusion that the hardest challenges are now about designing environments and feedback loops.

**[Context Engineering for Coding Agents](https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html)** — Birgitta Böckeler, Thoughtworks (February 2026)
A primer on the features Claude Code and other tools provide for shaping agent context — CLAUDE.md, rules, skills, subagents, hooks — and how to think about them strategically.

**[Folding Context](https://newsletter.squishy.computer/p/folding-context)**
On managing context windows in long agentic sessions. Referenced in the March 2026 Vibe-to-Value meeting.

---

## Spec-driven development

**[Spec-Driven Development with AI — spec-kit](https://github.com/github/spec-kit/blob/main/spec-driven.md)** — GitHub
GitHub's approach to SDD, including the concept of a "constitutional foundation" for enforcing architectural discipline.

**[Understanding Spec-Driven Development: Kiro, spec-kit, and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html)** — Birgitta Böckeler, Thoughtworks (October 2025)
An honest evaluation of three SDD tools with observations on what works, what doesn't, and open questions about real-world applicability.

---

## Agentic workflows

**[Yaks](https://github.com/mattwynne/yaks)**
An iterative, emergent shared TODO list for humans and robots. Referenced in the March 2026 Vibe-to-Value meeting.

**[Stripe Minions](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents)**
Stripe's write-up on their one-shot end-to-end coding agents, including how they use pre-push hooks and shift feedback left.

---

## Skills and tools

**[Superpowers](https://github.com/obra/superpowers)**
A full agentic development workflow built on composable skills — spec, planning, TDD, subagent-driven implementation, code review, git worktrees. Installable directly into Claude Code.

**[Beads](https://github.com/steveyegge/beads)** — Steve Yegge
Persistent, structured memory for coding agents. Replaces markdown task lists with a dependency-aware, git-backed issue tracker that travels with your code. Solves the "50 First Dates" problem — agents waking up with no memory of previous sessions. Pairs well with Claude Code for long-horizon tasks and multi-agent workflows.

**[dev-skills](https://github.com/teambrilliant/dev-skills)**
Core dev lifecycle skills for Claude Code: decompose → shape → plan → implement → QA.

**[tap-skills](https://github.com/teambrilliant/tap-skills)**
Methodology layer for human+agent teams: repo readiness audits, blast radius analysis, system health, retrospectives.

**[claude-code-safety-net](https://github.com/kenryu42/claude-code-safety-net)**
A Claude Code hook that should catch destructive git and filesystem commands before they execute.

**[Skills.sh](https://skills.sh)**
The open skills ecosystem — community-contributed skills for Claude Code and other agents.

---

## Internal

**[8th Light Awesome AI Prompts](https://github.com/8thlight/awesome-ai-prompts)** — our internal collection of prompts and skills. Check here before building something from scratch.

**[AI at 8th Light](https://8thlight.slack.com/docs/T026MULUJ/F0AL4HPVCGZ)** — the Slack Canvas with tools, access info, expert directory, and meeting notes.
