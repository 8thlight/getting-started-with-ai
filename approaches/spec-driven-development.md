# Spec-Driven Development

Spec-driven development (SDD) is the practice of writing a specification before writing code with AI — making the spec, not the code, the primary artifact you work from. The agent implements against the spec rather than against a prompt.

The definition is still in flux. At minimum, SDD means spec-first: you write a clear description of what you're building before the agent touches implementation. Some approaches go further — keeping the spec as a living document that evolves alongside the code (spec-anchored), or even treating the spec as the only file humans edit and generating code from it entirely (spec-as-source).

---

## Why it matters for agentic work

A well-written spec does the same thing a failing test does — it gives the agent a clear definition of done. The difference is scope: a test defines the behavior of a single function; a spec defines the behavior of a feature or system.

Without a spec, agents work from prompts that are often underspecified. They fill in gaps with reasonable-sounding assumptions that may or may not match what you actually want. The longer the task, the more those assumptions compound.

With a spec, the agent has something to verify its work against. It can also surface misunderstandings earlier — during spec review rather than during code review.

---

## What a spec is

A spec is a structured, behavior-oriented document written in natural language that describes what a piece of software should do. It's different from the general context documents you put in a `CLAUDE.md` or memory bank — those apply across all sessions in a project. A spec is specific to a feature or task.

Practically, a spec might include:
- What the feature does at a high level
- Functional requirements (what it should do)
- Acceptance criteria (how you'll know it's done)
- Data models or interface definitions
- Edge cases and constraints
- What's explicitly out of scope

The level of detail depends on the task. A small bug fix doesn't need a full spec. A new feature with multiple moving parts probably does.

---

## Tools and approaches

The SDD space is evolving fast. A few tools worth knowing about:

**[spec-kit](https://github.com/github/spec-kit)** — GitHub's open source SDD toolkit. Works with slash commands in Claude Code and other coding assistants. Creates a structured set of spec files (requirements, design, tasks) per feature. More involved than writing a spec manually, but good for larger features.

**[Kiro](https://kiro.dev/)** — a VS Code-based tool from Amazon that guides you through Requirements → Design → Tasks. Lightweight and opinionated.

**Superpowers** — the `brainstorming` and `writing-plans` skills cover much of what SDD does, without calling it SDD. Worth trying if you're already using Superpowers before introducing a separate tool.

**Manual approach** — write a Markdown spec file yourself, drop it in your project, and reference it when prompting Claude Code. Simpler and more flexible than any of the above.

---

## Honest caveats

Birgitta Böckeler's [analysis of SDD tools](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) is worth reading before going deep on any of them. Her main observations: the term is poorly defined and semantically overloaded, the tools tend to generate a lot of verbose markdown that's tedious to review, and there are real open questions about how this works for brownfield codebases and problems of varying size.

The underlying principle — specify clearly before implementing — is solid. The tooling around it is still maturing.

---

## Further reading

- [Spec-Driven Development with AI — spec-kit](https://github.com/github/spec-kit/blob/main/spec-driven.md)
- [Understanding Spec-Driven Development: Kiro, spec-kit, and Tessl](https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) — Birgitta Böckeler, Thoughtworks
