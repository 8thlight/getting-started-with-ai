# Prompt Library

A collection of prompts that work well for common developer tasks. Copy, adapt, and make them your own.

For our internal collection of prompts and skills, see the [8th Light Awesome AI Prompts](https://github.com/8thlight/awesome-ai-prompts).

---

A few ground rules before using any of these:
- Don't paste proprietary or client code into Claude without checking your organization's policy first.
- The more context you add, the better the output. These prompts are templates — fill in the bracketed parts with real details.
- If the first response isn't right, push back in the same conversation rather than starting over.

---

## Output styles in Claude Code

Before diving into individual prompts, it's worth knowing that Claude Code has built-in output styles that change how it responds across your entire session. Run `/config` and select **Output style** to switch.

Three built-in options:

- **Default** — standard coding assistant behavior
- **Explanatory** — adds "Insights" between responses explaining implementation choices and codebase patterns. Good when you want to understand *why*, not just get the code.
- **Learning** — collaborative mode where Claude adds `TODO(human)` markers in the code for you to implement yourself, and asks you to contribute pieces rather than writing everything for you. Worth trying if you're actively trying to build skills, not just get things done.

You can also create custom output styles as Markdown files in `~/.claude/output-styles` (user-level) or `.claude/output-styles` (project-level). Full docs: [code.claude.com/docs/en/output-styles](https://code.claude.com/docs/en/output-styles).

---

## Prompts

- [Code Review](#code-review)
- [Debugging](#debugging)
- [Explain a Codebase](#explain-a-codebase)
- [Write Tests](#write-tests)
- [Refactoring](#refactoring)
- [Write a Git Commit Message](#write-a-git-commit-message)
- [Rubber Duck a Problem](#rubber-duck-a-problem)
- [Draft Technical Documentation](#draft-technical-documentation)
- [Summarize a Pull Request](#summarize-a-pull-request)
- [Explore a New Technology](#explore-a-new-technology)

---

## Code Review

```
Review this code for readability, correctness, and potential issues.

Context: [brief description of what this code does and where it lives in the project]

Focus on:
- Logic errors or edge cases I might have missed
- Anything that would surprise a new contributor
- Naming or structure that could be clearer

Don't rewrite it — flag issues and explain why they're worth addressing.

[paste code]
```

**When to use:** Before opening a PR, or when you want a second opinion on something you're not sure about.

---

## Debugging

```
I'm trying to [what you're trying to do].

Expected behavior: [what should happen]
Actual behavior: [what's happening instead]
What I've already tried: [list anything you've ruled out]

Here's the relevant code:
[paste code]

Here's the error output (if any):
[paste error]

What am I missing?
```

**When to use:** When you're stuck and need a fresh set of eyes.

---

## Explain a Codebase

```
I'm new to this codebase and trying to get oriented. Can you help me understand:

1. What does this project do at a high level?
2. How is it structured — what are the main directories and what lives where?
3. What's the entry point and how does a typical request/operation flow through it?
4. Are there any non-obvious patterns or conventions I should know about?

Here's the project structure:
[paste output of `ls` or `tree`]

Here are a few key files to start with:
[paste 1-3 files or excerpts]
```

**When to use:** When you're joining a project or picking up code you haven't touched in a while. Works well in Claude Code where it can read the files directly.

---

## Write Tests

```
Write tests for this function.

Language/framework: [e.g. TypeScript with Jest, Ruby with RSpec]
Test style: [match the existing tests if I share them, or describe what you want]

Cover:
- The happy path
- Edge cases (empty input, nulls, boundary values)
- Any error conditions

Here's the function:
[paste code]

Here's an example of an existing test in this project for style reference:
[paste existing test — optional but helpful]
```

**When to use:** When adding test coverage to existing code, or when you want a draft to work from before writing tests yourself.

---

## Refactoring

```
Refactor this code with the following goals:
- [goal 1, e.g. "reduce duplication"]
- [goal 2, e.g. "make the logic easier to follow"]
- [goal 3, e.g. "break this into smaller functions"]

Constraints:
- Don't change external behavior
- Keep the same function signatures unless there's a strong reason to change them
- [any other constraints]

Here's the code:
[paste code]

Explain what you changed and why.
```

**When to use:** When code is working but hard to read, maintain, or extend. Being explicit about goals and constraints prevents Claude from going further than you want.

---

## Write a Git Commit Message

```
Write a git commit message for these changes.

Format: [conventional commits / imperative mood / your team's format]
Scope: [what part of the codebase this touches]

Here's the diff:
[paste git diff or description of changes]
```

**When to use:** When you want a well-structured commit message without staring at the diff yourself. If you have GitHub connected via MCP, Claude Code can pull the diff directly — you won't need to paste anything.

---

## Rubber Duck a Problem

```
I'm stuck on something and want to think through it out loud.

What I'm trying to do: [goal]
What I've tried: [approaches so far]
Where I'm stuck: [the specific thing that's blocking you]

Ask me clarifying questions if anything is unclear. Help me think through this rather than just giving me an answer.
```

**When to use:** When you're not sure what the right question is yet. Asking Claude to ask *you* questions often moves things faster than asking for a solution directly.

---

## Draft Technical Documentation

```
Write documentation for this [function / module / API endpoint / system].

Audience: [who will read this — other developers, external users, etc.]
Format: [JSDoc / Markdown README section / inline comments / etc.]
Tone: [technical and concise / plain English / etc.]

Include:
- What it does
- Parameters / inputs and their types
- Return value / outputs
- Any important edge cases or caveats
- A usage example

Here's the code:
[paste code]
```

**When to use:** When writing documentation from scratch or updating docs after a change. Always review what it produces — Claude won't know internal conventions or undocumented behavior unless you tell it.

---

## Summarize a Pull Request

```
Summarize this pull request for [audience: e.g. a reviewer, a changelog, a non-technical stakeholder].

Include:
- What changed and why
- Any notable decisions or tradeoffs
- Anything a reviewer should pay particular attention to

Here's the PR description and/or diff:
[paste]
```

**When to use:** When writing PR descriptions, release notes, or communicating changes to someone who didn't write the code.

---

## Explore a New Technology

```
I'm evaluating [technology / library / framework] for [use case].

Help me understand:
1. What problem does it solve, and what are the alternatives?
2. What are the main tradeoffs — where does it shine and where does it struggle?
3. What does a minimal working example look like?
4. What should I watch out for when getting started?

My context: [brief description of your stack and what you're trying to do]
```

**When to use:** When you're researching something new and want a grounded starting point before reading the docs. Good for cutting through marketing language.

---

*Have a prompt that works well? Add it here — open a PR or drop it in #ai-explorers.*
