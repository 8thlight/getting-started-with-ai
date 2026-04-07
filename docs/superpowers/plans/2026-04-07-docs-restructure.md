# AI at 8th Light — Docs Restructure & Editorial Pass

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Reorganize flat markdown files into the intended folder structure, fix all broken internal links, merge duplicate content, and apply the editorial improvements identified in the review pass.

**Architecture:** Files move from root-level flat names (e.g., `harness-engineering.md`) to a hierarchical folder structure matching the TODO.md intent (e.g., `02-path-a-assisted-development/harness-engineering.md`). All internal links are updated to match the new paths. Content issues are addressed file-by-file after the structural work is complete.

**Tech Stack:** Markdown, git mv for moves (to preserve history), shell for directory creation.

---

## File Mapping Reference

| Current flat file | New location |
|---|---|
| `first-steps.md` | `00-getting-oriented/first-steps.md` |
| `the-landscape.md` | `00-getting-oriented/the-landscape.md` |
| `how-to-prompt.md` | `01-foundations/how-to-prompt.md` |
| `claude-setup.md` | `01-foundations/claude-setup.md` |
| `prompts-README.md` | `01-foundations/prompts/README.md` |
| `path-a-README.md` | `02-path-a-assisted-development/README.md` |
| `claude-code-basics.md` | `02-path-a-assisted-development/claude-code-basics.md` |
| `harness-engineering.md` | `02-path-a-assisted-development/harness-engineering.md` |
| `approaches-harness-engineering.md` | `approaches/harness-engineering.md` (merged — see Task 5) |
| `skills-and-workflows.md` | `02-path-a-assisted-development/skills-and-workflows.md` |
| `best-practices.md` | `02-path-a-assisted-development/best-practices.md` |
| `path-b-README.md` | `03-path-b-building-ai-apps/README.md` |
| `what-could-i-build.md` | `03-path-b-building-ai-apps/what-could-i-build.md` |
| `chatbots-101.md` | `03-path-b-building-ai-apps/chatbots-101.md` |
| `rag-and-vectors.md` | `03-path-b-building-ai-apps/rag-and-vectors.md` |
| `mcp-and-tools.md` | `03-path-b-building-ai-apps/mcp-and-tools.md` |
| `agentic-systems.md` | `03-path-b-building-ai-apps/agentic-systems.md` |
| `safety.md` | `03-path-b-building-ai-apps/safety.md` |
| `approaches-README.md` | `approaches/README.md` |
| `approaches-spec-driven-development.md` | `approaches/spec-driven-development.md` |
| `approaches-context-engineering.md` | `approaches/context-engineering.md` |
| `advanced-multi-agent-tdd.md` | `advanced/multi-agent-tdd.md` |
| `resources-README.md` | `05-resources/README.md` |
| `resources-courses.md` | `05-resources/courses.md` |
| `resources-docs.md` | `05-resources/docs-and-references.md` |
| `resources-further-reading.md` | `05-resources/further-reading.md` |
| `README.md` | `README.md` (stays at root) |
| `GLOSSARY.md` | `GLOSSARY.md` (stays at root) |
| `CONTRIBUTING.md` | `CONTRIBUTING.md` (stays at root) |

---

## Task 1: Create folder structure

- [ ] **Step 1: Create all required directories**

```bash
mkdir -p 00-getting-oriented
mkdir -p 01-foundations/prompts
mkdir -p 02-path-a-assisted-development
mkdir -p 03-path-b-building-ai-apps
mkdir -p approaches
mkdir -p advanced
mkdir -p 05-resources
```

- [ ] **Step 2: Verify directories exist**

```bash
ls -d */
```

Expected output includes: `00-getting-oriented/`, `01-foundations/`, `02-path-a-assisted-development/`, `03-path-b-building-ai-apps/`, `approaches/`, `advanced/`, `05-resources/`

---

## Task 2: Move files into folder structure

Use `git mv` throughout so history is preserved.

- [ ] **Step 1: Move 00-getting-oriented files**

```bash
git mv first-steps.md 00-getting-oriented/first-steps.md
git mv the-landscape.md 00-getting-oriented/the-landscape.md
```

- [ ] **Step 2: Move 01-foundations files**

```bash
git mv how-to-prompt.md 01-foundations/how-to-prompt.md
git mv claude-setup.md 01-foundations/claude-setup.md
git mv prompts-README.md 01-foundations/prompts/README.md
```

- [ ] **Step 3: Move 02-path-a files**

```bash
git mv path-a-README.md 02-path-a-assisted-development/README.md
git mv claude-code-basics.md 02-path-a-assisted-development/claude-code-basics.md
git mv harness-engineering.md 02-path-a-assisted-development/harness-engineering.md
git mv skills-and-workflows.md 02-path-a-assisted-development/skills-and-workflows.md
git mv best-practices.md 02-path-a-assisted-development/best-practices.md
```

- [ ] **Step 4: Move 03-path-b files**

```bash
git mv path-b-README.md 03-path-b-building-ai-apps/README.md
git mv what-could-i-build.md 03-path-b-building-ai-apps/what-could-i-build.md
git mv chatbots-101.md 03-path-b-building-ai-apps/chatbots-101.md
git mv rag-and-vectors.md 03-path-b-building-ai-apps/rag-and-vectors.md
git mv mcp-and-tools.md 03-path-b-building-ai-apps/mcp-and-tools.md
git mv agentic-systems.md 03-path-b-building-ai-apps/agentic-systems.md
git mv safety.md 03-path-b-building-ai-apps/safety.md
```

- [ ] **Step 5: Move approaches files (not harness-engineering yet — see Task 5)**

```bash
git mv approaches-README.md approaches/README.md
git mv approaches-spec-driven-development.md approaches/spec-driven-development.md
git mv approaches-context-engineering.md approaches/context-engineering.md
```

- [ ] **Step 6: Move advanced and resources files**

```bash
git mv advanced-multi-agent-tdd.md advanced/multi-agent-tdd.md
git mv resources-README.md 05-resources/README.md
git mv resources-courses.md 05-resources/courses.md
git mv resources-docs.md 05-resources/docs-and-references.md
git mv resources-further-reading.md 05-resources/further-reading.md
```

- [ ] **Step 7: Commit the structure**

```bash
git add -A
git commit -m "chore: reorganize flat docs into folder structure"
```

---

## Task 3: Handle the duplicate harness-engineering files

`approaches-harness-engineering.md` (now `approaches/harness-engineering.md`) and `02-path-a-assisted-development/harness-engineering.md` have nearly identical content. They serve different purposes and should stay separate but differentiated:

- `02-path-a-assisted-development/harness-engineering.md` — practical, action-oriented. Keeps the full "Further reading" and "What's next" sections. Already has the richer content (it was the original root version).
- `approaches/harness-engineering.md` — conceptual framing. Same substance, but needs the "Further reading" section added (the approaches version was missing it).

- [ ] **Step 1: Open `approaches/harness-engineering.md` and verify it ends with the Level up callout and has no Further reading section**

Read the file. Confirm the last block is:
```markdown
> **Level up:** Once your harness is in place, hooks let you automate it...
```

- [ ] **Step 2: Append Further reading section to `approaches/harness-engineering.md`**

Add after the Level up callout:

```markdown
---

## Further reading

The concept is well documented in [Harness Engineering for Coding Agent Users](https://martinfowler.com/articles/harness-engineering.html) by Birgitta Böckeler at Thoughtworks — published April 2026 and worth reading in full. It goes deeper into guides vs. sensors, computational vs. inferential controls, harness templates, and the role of the human in steering the whole system.

The [OpenAI harness engineering piece](https://openai.com/index/harness-engineering/) is also worth reading — it documents what their harness looks like in practice: layered architecture enforced by custom linters and structural tests, and recurring sweeps that scan for drift and have agents suggest fixes.

For a practical implementation you can install directly into Claude Code, see the [dev-skills repo](https://github.com/teambrilliant/dev-skills) which includes QA verification as part of the full dev lifecycle workflow.
```

- [ ] **Step 3: Commit**

```bash
git add approaches/harness-engineering.md
git commit -m "chore: add further reading to approaches/harness-engineering.md"
```

---

## Task 4: Fix broken links in 02-path-a-assisted-development/

All links in this folder were authored expecting the folder structure, so most are already correct. Two need fixing.

- [ ] **Step 1: Fix the dead `tdd-with-agents.md` link in `claude-code-basics.md`**

Find in `02-path-a-assisted-development/claude-code-basics.md`:
```markdown
Once you're comfortable with a basic session, the next step is understanding how Claude Code fits into a test-driven workflow. Head to [tdd-with-agents.md](./tdd-with-agents.md).
```

Change to:
```markdown
Once you're comfortable with a basic session, the next step is understanding how Claude Code fits into a test-driven workflow. Head to [best-practices.md](./best-practices.md#tdd).
```

- [ ] **Step 2: Fix the broken Level up link in `best-practices.md`**

Find in `02-path-a-assisted-development/best-practices.md`:
```markdown
> **Level up:** Try a two-agent workflow — one agent writes the tests, a separate agent implements against them without seeing the test code first. See [multi-agent TDD](./advanced/multi-agent-tdd.md).
```

Change to:
```markdown
> **Level up:** Try a two-agent workflow — one agent writes the tests, a separate agent implements against them without seeing the test code first. See [multi-agent TDD](../advanced/multi-agent-tdd.md).
```

- [ ] **Step 3: Commit**

```bash
git add 02-path-a-assisted-development/claude-code-basics.md 02-path-a-assisted-development/best-practices.md
git commit -m "fix: repair tdd-with-agents dead link and best-practices multi-agent-tdd path"
```

---

## Task 5: Fix README.md — getting-oriented link

The README references `./00-getting-oriented/README.md` but that file doesn't exist. The folder has `the-landscape.md` as its entry point.

- [ ] **Step 1: Edit README.md**

Find:
```markdown
**If you have an hour:** Work through [Getting Oriented](./00-getting-oriented/README.md). You'll come away with a mental model of how all the pieces fit together and a concrete first action.
```

Change to:
```markdown
**If you have an hour:** Work through [The Landscape](./00-getting-oriented/the-landscape.md). You'll come away with a mental model of how all the pieces fit together and a concrete first action.
```

- [ ] **Step 2: Commit**

```bash
git add README.md
git commit -m "fix: correct getting-oriented link in README to point to the-landscape.md"
```

---

## Task 6: Content edits — README.md opening tone

- [ ] **Step 1: Revise the opening**

Current:
```markdown
AI is moving fast. If you've felt behind, or unsure where to start — that's not a personal failing. That's a completely reasonable way to feel. The goal here is to give you a real starting point.

This walks you through the foundational concepts, gets you set up with the right tools, and then helps you find the path that actually matches what you're trying to do. By the end of it, you'll know what to learn next and why.
```

Change to:
```markdown
AI is moving fast. If you're not sure where to start, or which parts are actually worth your time — this is the place to start.

This walks you through the foundational concepts, gets you set up with the right tools, and then helps you find the path that matches what you're trying to do.
```

- [ ] **Step 2: Commit**

```bash
git add README.md
git commit -m "fix: revise README opening — remove patronizing framing and overcommitted promise"
```

---

## Task 7: Content edits — GLOSSARY.md

- [ ] **Step 1: Fix the token definition**

Find:
```markdown
roughly three to four characters, or about three-quarters of a word
```

Change to:
```markdown
roughly four characters, or about three-quarters of a word
```

- [ ] **Step 2: Remove the "no understanding" sentence from the LLM section in the-landscape.md**

This edit is in `00-getting-oriented/the-landscape.md`, not GLOSSARY.md. See Task 9.

- [ ] **Step 3: Soften the fine-tuning "won't need" claim**

Find in GLOSSARY.md:
```markdown
*When it comes up: Fine-tuning is sometimes proposed as a solution to hallucination or inconsistency. Often, good prompting and grounding gets you further with less effort.*
```

Change to:
```markdown
*When it comes up: Fine-tuning is sometimes proposed as a solution to hallucination or inconsistency. For many use cases, good prompting and grounding gets you further with less effort — but there are legitimate cases for it, particularly when consistent output format or domain-specific vocabulary matters.*
```

- [ ] **Step 4: Fix the LangChain entry — move editorial opinion to a note**

Find:
```markdown
A framework for building applications with LLMs. It provides abstractions for common patterns — chaining prompts together, connecting to tools and data sources, building agents. For many use cases, calling the model API directly is simpler.
```

Change to:
```markdown
A framework for building applications with LLMs. It provides abstractions for common patterns — chaining prompts together, connecting to tools and data sources, building agents.

*Worth knowing: LangChain adds abstraction on top of direct API calls. For many use cases, calling the API directly is simpler — LangChain is most useful when your workflow is complex enough to benefit from the structure.*
```

- [ ] **Step 5: Remove the star count from Skills entry**

Find:
```markdown
*See [Skills.sh](https://skills.sh) for the broader ecosystem, [Superpowers](https://github.com/obra/superpowers) for a full agentic development workflow built on skills (120k stars, installable directly into Claude Code)
```

Change to:
```markdown
*See [Skills.sh](https://skills.sh) for the broader ecosystem, [Superpowers](https://github.com/obra/superpowers) for a full agentic development workflow built on composable skills (installable directly into Claude Code)
```

- [ ] **Step 6: Commit**

```bash
git add GLOSSARY.md
git commit -m "fix: token definition, soften fine-tuning claim, fix LangChain editorial, remove star count"
```

---

## Task 8: Content edits — 00-getting-oriented/the-landscape.md

- [ ] **Step 1: Remove the diagram placeholder comment**

Find:
```markdown
Here's how everything relates — a diagram will live here, but the text version:
```

Change to:
```markdown
Here's how everything relates:
```

- [ ] **Step 2: Revise the Claude Desktop "chat window" characterization**

Find:
```markdown
**MCP is what makes Claude Desktop powerful.** Without it, Claude Desktop is a chat window. With it, Claude can reach into your actual environment.
```

Change to:
```markdown
**MCP is what makes Claude Desktop more than a chat interface.** Without it, Claude Desktop is a capable chat client — file uploads, Projects, and all the standard Claude features. With it, Claude can reach into your actual environment: filesystem, GitHub, databases, Slack.
```

- [ ] **Step 3: Commit**

```bash
git add 00-getting-oriented/the-landscape.md
git commit -m "fix: remove diagram placeholder, soften Claude Desktop characterization"
```

---

## Task 9: Content edits — 01-foundations/how-to-prompt.md

- [ ] **Step 1: Revise the opening framing**

Find:
```markdown
Prompting isn't a special skill — it's just communication.
```

Change to:
```markdown
Prompting is a learnable skill — and the same things that make a request clear to a colleague make it clear to Claude: context, specificity, and a sense of what "good" looks like.
```

- [ ] **Step 2: Soften the reliability claim**

Find:
```markdown
Claude will follow reasonable instructions.
```

Change to:
```markdown
Claude will generally follow reasonable instructions.
```

- [ ] **Step 3: Commit**

```bash
git add 01-foundations/how-to-prompt.md
git commit -m "fix: soften prompting framing and instruction-following reliability claim"
```

---

## Task 10: Content edits — 01-foundations/claude-setup.md

- [ ] **Step 1: Soften the 200-line claim**

Find:
```markdown
Keep it focused and under 200 lines. If it gets long, Claude's adherence starts to degrade. Break detailed rules into separate files in `.claude/rules/` and reference them from the main file.
```

Change to:
```markdown
Keep it focused — under 200 lines is a reasonable target. In practice, longer files tend to dilute adherence, though the exact threshold varies. Break detailed rules into separate files in `.claude/rules/` and reference them from the main file.
```

- [ ] **Step 2: Add caveat to the plugin install commands**

Find the block ending with:
```markdown
Once connected, Claude Code can query repos, summarize PRs, and look up issues without leaving your terminal session. Run `claude mcp list` to see what's configured.
```

After the hook install code block, add:
```markdown
*The plugin installation syntax may change as the tooling evolves. Check the [claude-code-safety-net repo](https://github.com/kenryu42/claude-code-safety-net) for current install instructions.*
```

- [ ] **Step 3: Commit**

```bash
git add 01-foundations/claude-setup.md
git commit -m "fix: soften 200-line claim, note plugin install commands may change"
```

---

## Task 11: Content edits — 05-resources/courses.md

- [ ] **Step 1: Fix the Anthropic Academy section — remove useless individual links**

Replace the entire Anthropic Academy section with:

```markdown
## Anthropic Academy

8th Light has a Claude subscription — Anthropic Academy courses are included. Browse the full catalog at [anthropic.skilljar.com](https://anthropic.skilljar.com).

**Recommended starting points:**
- **Claude 101** — using Claude for everyday work tasks. Good first stop if you're new to Claude.
- **Claude Code in Action** — integrating Claude Code into your development workflow. Start here for Path A.
- **AI Fluency** — working with AI systems effectively, efficiently, ethically, and safely.
- **Building with the Claude API** — the full spectrum of working with Anthropic models via the API. Start here for Path B.
```

(Remove individual links — they all resolved to the same homepage.)

- [ ] **Step 2: Move "AI Engineering" by Chip Huyen to Path B**

Remove from "For Path A":
```markdown
- *AI Engineering* by Chip Huyen — building applications with foundation models, evaluation, and the new AI stack
```

Add to "For Path B":
```markdown
- *AI Engineering* by Chip Huyen — building applications with foundation models, evaluation, and the new AI stack
```

- [ ] **Step 3: Fix the O'Reilly browse link**

Find:
```markdown
Browse more: [O'Reilly AI & ML shelf](https://www.oreilly.com/library/view/temporary-access/)
```

Change to:
```markdown
Browse more at [oreilly.com](https://www.oreilly.com) — search for AI or LLM titles in the catalog.
```

- [ ] **Step 4: Commit**

```bash
git add 05-resources/courses.md
git commit -m "fix: fix Academy links, recategorize AI Engineering book, fix O'Reilly placeholder URL"
```

---

## Task 12: Content edits — approaches/spec-driven-development.md

- [ ] **Step 1: Add Amazon attribution to Kiro**

Find:
```markdown
**[Kiro](https://kiro.dev/)** — a VS Code-based tool that guides you through Requirements → Design → Tasks. Lightweight and opinionated.
```

Change to:
```markdown
**[Kiro](https://kiro.dev/)** — a VS Code-based tool from Amazon that guides you through Requirements → Design → Tasks. Lightweight and opinionated.
```

- [ ] **Step 2: Commit**

```bash
git add approaches/spec-driven-development.md
git commit -m "fix: note Kiro's Amazon origin"
```

---

## Task 13: Archive TODO.md and final cleanup

- [ ] **Step 1: Archive TODO.md**

```bash
mkdir -p docs/archive
git mv TODO.md docs/archive/2026-04-07-review-checklist.md
```

- [ ] **Step 2: Verify final file structure**

```bash
find . -name "*.md" -not -path "./.git/*" -not -path "./docs/*" | sort
```

Expected: Only `README.md`, `GLOSSARY.md`, `CONTRIBUTING.md` at root. Everything else in subdirectories.

- [ ] **Step 3: Final commit**

```bash
git add -A
git commit -m "chore: archive TODO, verify final structure"
```

---

## Items requiring human verification before publishing

These cannot be verified from the repo and need a manual check:

1. **Harness Engineering article URL** — verify `https://martinfowler.com/articles/harness-engineering.html` is live (cited as "published April 2026").
2. **OpenAI harness engineering piece** — verify `https://openai.com/index/harness-engineering/` is live.
3. **Travis Frisinger's title** in README.md — confirm "Head of Agentic AI" is still current.
4. **Anthropic Academy access** — confirm 8th Light's subscription includes course access.
5. **Voyage AI recommendation** — confirm Anthropic still recommends Voyage AI for embeddings.
6. **Claude Code install URLs** in `claude-setup.md` — test `https://claude.ai/install.sh` live.
7. **`/context` command** in `approaches/context-engineering.md` — verify this command exists in current Claude Code.
8. **Diagram decision** in `the-landscape.md` — is a visual diagram coming, or is the ASCII text the final version?
