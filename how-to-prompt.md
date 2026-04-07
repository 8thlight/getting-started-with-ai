# How to Prompt

Prompting isn't a special skill — it's just communication. The same things that make a request clear to a colleague make it clear to Claude: context, specificity, and a sense of what "good" looks like.

---

## The core habits

**Give context before asking**

Claude doesn't know your codebase, your project, or what you've already tried. The more relevant background you include upfront, the less it has to guess — and the less you have to correct.

This doesn't mean writing paragraphs of preamble. It means including the things that would matter if you were handing this task to a new colleague: what you're working on, what constraints exist, what you've already ruled out.

**Be specific about what you want**

Vague requests get vague responses. "Make this better" could mean a dozen things. "Refactor this function to be more readable — prefer smaller helper functions and clear variable names, don't change behavior" is much harder to misread.

If you have a preference about format, length, or style, say so. Claude will follow reasonable instructions. If you find yourself repeating the same instructions across conversations, that's a sign it belongs in your `CLAUDE.md` file — see [CLAUDE.md in the glossary](../GLOSSARY.md#claudemd) for more.

> **Level up:** The practice of deliberately shaping everything an agent sees — not just individual prompts — is called context engineering. See [context-engineering.md](../approaches/context-engineering.md).

**Iterate, don't restart**

If the first response isn't right, push back in the same conversation rather than starting over. Claude carries everything from earlier in the current conversation — use that rather than starting over with a fresh prompt.

**Tell it when something is wrong**

Claude will sometimes produce output that's confidently wrong. Saying "this is incorrect — [reason]" works better than accepting bad output or abandoning the conversation.

---

## Worked examples

### Weak vs. strong: explaining code

**Weak**
> "What does this do?"

**Stronger**
> "I'm working in a Rails app and inherited this service object. Can you walk me through what it does, explain the non-obvious parts, and flag anything that looks like a potential bug or code smell?"

The stronger version tells Claude what kind of project it's in, what your goal is (understanding it, not just describing it), and what else you want beyond a basic explanation.

---

### Weak vs. strong: writing a draft

**Weak**
> "Write an email about the project delay."

**Stronger**
> "Write an email to a client letting them know the release is delayed by one week due to an unexpected dependency issue. Tone should be direct but not alarming — we have a plan and want them to feel confident. Keep it short, two or three paragraphs."

Same task, but the stronger version gives Claude the audience, the reason, the tone, and the length. That's most of what it needs.

---

### Weak vs. strong: debugging

**Weak**
> "Why isn't this working?"

**Stronger**
> "This function is supposed to parse a date string and return a Unix timestamp. It works for most inputs but returns NaN for dates in the format 'DD/MM/YYYY'. Here's the function and a failing test case. What's wrong?"

Describing what it's supposed to do, what it actually does, and where it fails gives Claude something concrete to work with. "Why isn't this working" requires it to guess at all three.

---

### Weak vs. strong: generating ideas

**Weak**
> "Give me some ideas for my project."

**Stronger**
> "I'm building a small tool that helps developers track which Claude prompts work well in their workflow. I want to add a feature that makes it easier to share prompts with teammates. What are three or four approaches I could take, with tradeoffs for each?"

You get something you can actually act on.

---

## When output isn't good

A few patterns that help:

- **It missed the point:** Restate what you actually want, more explicitly. Include an example of what good looks like if you have one.
- **It's too long / too short:** Just say so. "Tighter — cut this to the key points" works.
- **It's confidently wrong:** Tell it what's incorrect and why. Be specific — "this is wrong because X" gets further than "this is wrong."
- **It keeps drifting:** Your context window may be getting long. Start a fresh conversation with a clean, grounded prompt.

---

## Persistent instructions vs. per-request instructions

There are two kinds of instructions you give Claude: ones that should always apply, and ones that are specific to a single request.

The "always apply" kind — your tone preferences, output format, rules to follow, context about your project — shouldn't have to be repeated every time. Where you put them depends on how you're working:

- **claude.ai Projects** — type them into the Project instructions field. They'll apply to every conversation in that project.
- **Claude Desktop** — same idea, set per project in project settings.
- **Claude Code** — put them in your `CLAUDE.md` file. Claude reads it at the start of every session.
- **The API** — pass them as the `system` parameter in your request.

If you notice you're copying the same instructions into every conversation, that's a signal they belong somewhere persistent instead.

---

*For a library of prompts you can use or adapt, see the [prompts folder](./prompts/).*
*For Anthropic's full prompt engineering guide, see the [resources section](../05-resources/docs-and-references.md).*
