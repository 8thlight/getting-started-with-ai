# Skills and Workflows

Skills are reusable, installable capabilities for Claude Code — like plugins for your agent. Instead of writing the same instructions every session or keeping everything in a long `CLAUDE.md`, you install a skill once and Claude Code uses it when relevant. Some skills trigger automatically based on context. Others you invoke explicitly with a slash command.

---

## How skills work

A skill is a Markdown file with instructions that Claude Code loads when relevant. Skills live in your `.claude/` directory at the project or user level.

The difference from `CLAUDE.md`: `CLAUDE.md` gives Claude Code standing context about your project. Skills give it specific, reusable procedures for specific tasks. A `CLAUDE.md` might say "we use RSpec for testing." A skill for writing tests tells it exactly how to go about that.

You can combine skills too — a workflow skill (how to implement a feature) with a review skill (how to check the result) and a documentation skill (how to write it up), each doing one thing, invoked in sequence.

---

## Finding and installing skills

The main way to install skills is through Claude Code's plugin system. Run `/plugin` inside a session to browse, install, update, and manage what's available. Most skill collections publish to a marketplace you register once, then install from. Each repo's README will have the current install instructions — refer to those rather than any specific commands here, since the ecosystem moves fast.

A few places to look:

- **[Skills.sh](https://skills.sh)** — the open skills ecosystem, community-contributed
- **[8th Light Awesome AI Prompts](https://github.com/8thlight/awesome-ai-prompts)** — our internal collection, worth checking before building from scratch
- Individual repos published by the community (a few worth knowing are listed below)

---

## Skills worth knowing about

Here are some solid options — check each repo for current install instructions.

**[Superpowers](https://github.com/obra/superpowers)** — a full development workflow built on composable skills (useful if you want Claude Code to guide you through a structured process for writing and testing features). Covers spec, planning, TDD, subagent-driven implementation, code review, and git worktree management. Skills trigger automatically when relevant.

**[dev-skills](https://github.com/teambrilliant/dev-skills)** — core dev lifecycle skills covering the full cycle from decomposing work through QA. Methodology-agnostic and good for teams that want individual pieces without a full workflow system.

**[tap-skills](https://github.com/teambrilliant/tap-skills)** — focused on human+agent team dynamics. Includes repo readiness audits, blast radius analysis before merging, system health checks, and retrospectives. More relevant once you're running agents regularly on a team.

**[claude-code-safety-net](https://github.com/kenryu42/claude-code-safety-net)** — a hook rather than a skill, but worth installing early. Catches destructive git and filesystem commands before they execute.

---

## Writing your own

Once you've used a few skills, writing your own is straightforward. A skill is a Markdown file with instructions for Claude Code. Create a directory in `.claude/skills/` at the project or user level — the directory name becomes the slash command:

```
.claude/skills/pr-description/SKILL.md
```

```markdown
# pr-description

Write a pull request description for the current branch.

1. Run `git log main..HEAD --oneline` to see the commits
2. Run `git diff main...HEAD --stat` to see what changed
3. Write a description that covers:
   - What changed and why
   - Any notable decisions or tradeoffs
   - Anything a reviewer should pay attention to

Keep it concise. Use bullet points for the details section.
```

Invoke it with `/pr-description` in any session.

The older `.claude/commands/pr-description.md` format still works if you have existing setups — it just lacks the directory structure for supporting files. For new skills, use `.claude/skills/`.

You can write skills with Claude too — describe what you need and ask it to draft the Markdown, or use Superpowers' `writing-plans` skill for structure.

The pattern works for anything you find yourself asking Claude Code to do repeatedly — code review checklists, documentation templates, deployment runbooks, onboarding tasks for new repos.

---

## Workflow systems vs. individual skills

Some skill collections (Superpowers, dev-skills) are workflow systems — they enforce a sequence and expect you to work through it. Individual skills are more like tools you reach for when needed. Workflow systems give you consistency. Individual skills give you flexibility.

---

> **Level up:** Once you're comfortable with single-agent workflows, Superpowers supports parallel subagent workflows — multiple agents working on different tasks simultaneously with git worktree isolation. See the `dispatching-parallel-agents` and `using-git-worktrees` skills.

---

## What's next

Head to [Best Practices](./best-practices.md) for the patterns and lessons that don't fit neatly into any single doc.
