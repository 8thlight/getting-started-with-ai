# First Steps

Here's where to start.

---

## Step 1: Get access to Claude

If you don't have a Claude account yet, email software@8thlight.com to get set up. Claude is 8th Light's primary AI tool and your starting point for everything in this guide.

Once you're in, spend a few minutes just poking around. You don't need a plan yet.

---

## Step 2: Try these three prompts

These aren't exercises — they're things that will help you right now. For all three, you'll be using Claude in the browser at [claude.ai](https://claude.ai). Nothing to install yet.

If you'd rather start with the desktop app, download it at [claude.com/download](https://claude.com/download) — it has the same chat capabilities as the browser, plus MCP support for connecting Claude to local tools and your filesystem. Either works for these first steps.

**A note on code:** Before pasting any code into Claude, make sure it isn't proprietary or client-owned. When in doubt, use a personal project or a public repo instead.

**Explain unfamiliar code**

Find a piece of code you don't fully understand — from a personal project or public repo. Paste it in and ask:

> "Can you walk me through what this code does, and explain any parts that might be non-obvious?"

Pay attention to how much context you give it. Try it with just the function, then try it again with more surrounding context. Notice the difference.

**Write a test**

Pick a function that doesn't have great test coverage — again, from a personal or public project. Paste it in and ask:

> "Write unit tests for this function. Cover the happy path and any edge cases you can identify. Use [your test framework] and match the style of the existing tests if I share them."

Check what it produces. Run it. Fix what's wrong. The point isn't perfect output — it's getting a working draft in seconds instead of minutes.

**Rubber duck a problem**

If you're stuck on something, describe it to Claude the same way you'd describe it to a colleague:

> "I'm trying to [goal]. Here's what I've tried: [what you've done]. Here's what's happening instead: [the problem]. What am I missing?"

---

## Step 3: Get Claude Code set up

Claude Code is where things open up. Instead of copying code in and out of a chat window, Claude Code works directly in your terminal against your actual project.

You don't have to do this on day one — but it's the natural next move once you've gotten comfortable with the chat interface.

Setup instructions and a walkthrough are in [claude-code-basics.md](../02-path-a-assisted-development/claude-code-basics.md). When you're ready to go deeper, the [Claude Code in Action](https://anthropic.skilljar.com) course on Anthropic Academy is a solid end-to-end introduction.

---

## What's next

Once you've tried the prompts and have a feel for how Claude responds, the next step is building the habits that make it useful day-to-day — how to write better prompts, how to give Claude the right context, and what to watch out for.

Head to [how-to-prompt.md](../01-foundations/how-to-prompt.md) when you're ready.
