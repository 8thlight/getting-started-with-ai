# Harness Engineering

Harness engineering is the practice of building the testing and validation infrastructure that lets an AI agent verify its own work. The name comes from the idea of a test harness — the scaffolding that surrounds code under test and gives it something to run against.

This pays off most when you're working with Claude Code regularly. If you're just getting started, bookmark this and come back once you've had a few real sessions.

The core insight: an agent is only as reliable as the feedback it gets. If Claude Code can run your tests, check types, and lint after every change, it can catch its own mistakes and self-correct. If it can't, every change has to be reviewed by you manually before you know if it worked.

---

## What a harness looks like

A good harness for agentic work typically includes:

**Automated tests** — the foundation. Unit tests, integration tests, or both. Claude Code can run them after changes and use failures as signal. The more specific the failure messages, the faster it can correct course.

**Type checking** — if your language supports it, a type checker gives Claude Code immediate, precise feedback about interface mismatches. Faster and more specific than a runtime error.

**A linter** — catches style violations and common mistakes before they get committed. Also useful as a hook that runs automatically after file edits.

**A fast feedback loop** — ideally all of the above runs in seconds, not minutes. The longer the feedback cycle, the more Claude Code has to speculate about whether something worked before getting confirmation.

**Clear error messages** — this is underrated. Vague errors ("something went wrong") force Claude Code to guess at root cause. Specific errors ("expected string, got undefined at line 42 in UserService.validate") give it something to work with.

---

## What changes when you have it

Without a harness, Claude Code is generating code into a void. It can reason about what should work, but it has no way to confirm. You end up in a loop of making changes and manually testing.

With a harness, Claude Code can operate more autonomously. Give it a task, let it run, come back when it's done or stuck. The tests are the contract — if they pass, the task is complete. If they don't, it knows what to fix.

This is also what makes the [RPI workflow](../GLOSSARY.md#rpi-research--plan--implement) (Research → Plan → Implement) more reliable. The implement phase is only as trustworthy as the feedback the agent gets during execution.

---

## Getting there incrementally

You don't need a perfect harness before you start using Claude Code. But it's worth building toward one deliberately, especially on projects where you plan to use agents heavily.

A practical approach: treat every task that touches untested code as an opportunity to add tests. When Claude Code modifies a function, have it write tests for that function as part of the same task. Over time the coverage improves without requiring a dedicated test-writing sprint.

---

## Further reading

The concept is well documented in [Harness Engineering for Coding Agent Users](https://martinfowler.com/articles/harness-engineering.html) by Birgitta Böckeler at Thoughtworks — published April 2026 and worth reading in full. It goes deeper into guides vs. sensors, computational vs. inferential controls, harness templates, and the role of the human in steering the whole system.

The [OpenAI harness engineering piece](https://openai.com/index/harness-engineering/) is also worth reading — it documents what their harness looks like in practice: layered architecture enforced by custom linters and structural tests, and recurring sweeps that scan for drift and have agents suggest fixes.

For a practical implementation you can install directly into Claude Code, see the [dev-skills repo](https://github.com/teambrilliant/dev-skills) which includes QA verification as part of the full dev lifecycle workflow.

---

> **Level up:** Once your harness is in place, hooks let you automate it — running your linter or type checker after every file edit without having to ask. See the [Hooks entry in the glossary](../GLOSSARY.md#hooks-claude-code) and the [claude-code-safety-net](https://github.com/kenryu42/claude-code-safety-net) repo for a working example.

---

## What's next

Head to [skills-and-workflows.md](./skills-and-workflows.md) to see how installable skills can bring a lot of this infrastructure together out of the box.
