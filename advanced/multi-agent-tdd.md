# Multi-Agent TDD

This is a level up from [TDD with Claude Code](../02-path-a-assisted-development/best-practices.md#tdd). Get comfortable with single-agent TDD before trying this.

---

## The pattern

In standard TDD with Claude Code, one agent writes both the tests and the implementation. One risk is that the agent writes tests that pass its own implementation rather than tests that define the behavior you actually want.

The two-agent approach separates those concerns:

1. **Agent A writes the tests.** Its only job is to understand the requirements and write tests that define the expected behavior. It never sees the implementation.

2. **Agent B implements against the tests.** Its only job is to make the tests pass. It never sees the original requirements — only the tests.

The separation reduces the chance of Agent B writing tests that favor its own implementation. It has to satisfy the contract Agent A defined.

---

## Why it works

The test becomes a real specification rather than a verification of what was already built. If Agent B's implementation can't pass Agent A's tests, the mismatch surfaces earlier — sometimes revealing ambiguities in the requirements that a single-agent workflow would have papered over.

It mirrors how TDD works when done well with human developers: the person who writes the tests is thinking about behavior and interface, not implementation. Keeping those roles separate preserves that discipline.

---

## How to run it

The simplest approach uses two separate Claude Code sessions.

**Session 1 — write the tests:**
```
Your job is to write tests for the following requirement. Do not write any implementation code.

Requirement: [describe what the code should do]

Write tests that cover the happy path, edge cases, and failure modes. Use [test framework]. 
Match the style of existing tests in the project if there are any.
```

Review the tests before moving to Session 2. This is your checkpoint — if the tests don't capture what you actually want, fix them now.

**Session 2 — implement against the tests:**
```
Make these tests pass. Do not modify the tests. Do not add functionality beyond what 
the tests require.

[paste the tests]
```

Verify the tests pass — don't take Session 2's word for it. A session can report success while having quietly modified a test or written one that passes trivially. Check the actual test output.

---

## Variations

**Parallel sessions** — if you're using Superpowers or a workflow that supports parallel subagents, you can run both sessions simultaneously and merge afterward. This only works cleanly if the test and implementation are in clearly separate files.

**Different models** — some people run the test-writing agent on a larger model (Opus) and the implementation agent on a faster one (Sonnet). The theory is that writing good tests requires more reasoning; implementation is more mechanical. Worth experimenting with.

**Reviewer agent** — add a third agent after implementation that reads the requirements, the tests, and the implementation and flags any gaps or inconsistencies. Acts as a final check before you review.

---

## When it's worth the overhead

Two sessions take more time and coordination than one. It's most worth it when:

- The behavior is complex enough that a single agent may take shortcuts
- You're working on something where test quality matters a lot — security-sensitive code, core business logic, public APIs
- You want to use the tests as documentation and need them to be genuinely independent of the implementation

For routine tasks, single-agent TDD is usually enough.
