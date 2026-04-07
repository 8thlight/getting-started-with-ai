# Best Practices

Patterns and observations from people using Claude Code.

---

## Things that can go wrong

**Approving prompts without reading them.** Claude Code asks before running commands and making file changes. It's easy to approve everything quickly — but reading prompts is one of the more reliable safety levers you have. Worth slowing down for.

**Long sessions without checkpoints.** The longer Claude Code runs without a review, the harder it can be to understand what changed and why. Shorter, focused sessions with frequent commits tend to make mistakes easier to catch and revert.

**Trusting output in unfamiliar areas.** Claude Code is confident even when it's wrong. In parts of a codebase you know well, you'll catch mistakes. In parts you don't, you might not notice until later.

**Using it to avoid understanding something.** For routine tasks, delegating without fully understanding the output is a tradeoff some people make. For anything security-sensitive, architecturally important, or broken in a non-obvious way — understand it first. Delegating understanding is how you accumulate code you can't maintain.

---

## Things worth trying

**Leading with the outcome, not the steps.** Describing the end state can work better than describing the procedure. "Add input validation to the registration endpoint so that empty strings and nulls are rejected with a 422" gives Claude Code more room to find a good approach than walking it through each step — though for complex multi-part tasks, more explicit direction sometimes helps.

**A passing test as a definition of done.** A failing test that Claude Code needs to pass removes a lot of ambiguity about what "done" means. Worth noting that Claude Code can write tests that pass without really testing what matters — review them.

**One thing at a time.** Chaining multiple unrelated tasks tends to produce large diffs that are hard to review. Finishing one thing, reviewing it, then moving on tends to produce better output and keeps you more in control.

**Orientation before implementation on an unfamiliar codebase.** Asking Claude Code to read the codebase and explain how it's structured before touching anything surfaces assumptions early and tends to produce better implementation work afterward.

---

## Safety habits worth building

**Keep commits small and frequent.** The easier it is to revert, the more room you have to let Claude Code take bigger swings.

**Don't paste sensitive data.** API keys, credentials, PII, confidential business information — none of it should go into a Claude Code session. Also worth adding an explicit rule to your CLAUDE.md to prevent Claude Code from accidentally printing or echoing sensitive values during a session:

```markdown
## Security
- Never print, echo, or log API keys, tokens, or credentials
- Never read or display the contents of .env files
- If you need to reference an environment variable, reference it by name only
```

**If something goes wrong, Claude Code can help you recover.** Ask it to walk you through the right git commands for your situation — it knows `git stash`, `git reset`, `git reflog` and when to use them. That said, if Claude Code caused the problem, it's worth understanding what happened yourself before asking it to fix it.

**Hooks add a layer of protection.** The [claude-code-safety-net](https://github.com/kenryu42/claude-code-safety-net) is one example of a hook that should catch destructive git and filesystem commands before they execute. There are other hook-based tools in the community worth exploring too.

---

## TDD

Some people find that giving Claude Code one test at a time, rather than a full test file, keeps it from implementing more than what's been asked for. Others let it run more freely and review after.

If you notice Claude Code modifying tests rather than implementing against them, being explicit helps: "Make this test pass. Do not modify the test."

> **Level up:** Try a two-agent workflow — one agent writes the tests, a separate agent implements against them without seeing the test code first. See [multi-agent TDD](../advanced/multi-agent-tdd.md).

---

*Have something to add? Open a PR or bring it up in #ai-explorers.*
