# Evals

Traditional software testing checks deterministic behavior — a function either returns the right value or it doesn't. AI output is probabilistic. You're checking properties across a distribution, not exact values, and "correct" is often a matter of degree. That difference is what makes evaluating AI systems its own discipline. Skipping it doesn't eliminate the surprises — it just delays them.

> Code examples throughout are pseudocode — meant to illustrate the concept, not to run as-is.

---

## The spectrum

Evals range from reading a few outputs by hand to running automated pipelines on every deploy. Most teams move through this progression as their application matures.

**Manual spot-checking** is where everyone starts. Read outputs, judge quality, look for patterns in what's failing. It's slow and doesn't scale, but it builds intuition that's hard to get any other way — you learn what "bad" actually looks like for your use case, which shapes everything you build later. Name it for what it is: a starting point, not a strategy.

**Golden set testing** is the equivalent of a regression suite. You build a curated set of inputs with known expected outputs, run your system against them, and check whether the outputs meet your criteria. The criteria can be exact match, substring match, format conformance, or a custom scoring function — whatever captures the property you care about. A golden set catches regressions when you change your prompt, your retrieval strategy, or your model version.

**LLM-as-judge** uses a model to evaluate outputs from your application. This is useful for properties that are genuinely hard to specify precisely: tone, helpfulness, completeness, whether a response stayed on topic. You write a rubric describing what good looks like, pass an output to an evaluator model along with the rubric, and get a score back. The limitation to be honest about: the judge can be wrong too. LLM-as-judge works best when you've calibrated the judge against human ratings and you understand where it disagrees.

**Automated metrics** are the cheapest and most reliable evals to run continuously. For structured outputs, classification, and extraction tasks, you can measure precision, recall, and schema conformance automatically. These don't require a model call to evaluate — they're just code. If your application produces structured output, start here.

---

## Building a test set

Start with real inputs from real usage. Synthetic inputs miss the phrasing, ambiguity, and context that users actually bring. If you're building before launch, use inputs from stakeholders or internal testers — anything closer to real than fabricated.

A good test set covers four categories:

**Typical inputs** — the common case. These set the baseline and catch regressions in normal behavior.

**Edge cases** — unusual phrasing, missing information, ambiguous intent. Users don't always ask clean questions. Your test set should include the messier versions.

**Adversarial inputs** — attempts to confuse, manipulate, or jailbreak the system. Relevant in any user-facing application. Even if you don't expect malicious users, these expose fragility in your prompts.

**Known failure cases** — every time something goes wrong in production, add it to the set. Failures in the wild are the most valuable inputs you have. A test set that doesn't grow from production incidents will drift from reality.

---

## Eval patterns by application type

### Chatbots and Q&A

- Does the response answer the question asked?
- Is it grounded in the provided context, or does it add information that wasn't there?
- Does it correctly decline when the answer isn't in the context?
- Does fallback behavior work when retrieval fails or context is missing?

### Classification and triage

- Precision and recall per category — overall accuracy can hide badly behaving categories.
- Which categories does the model mix up? A confusion matrix tells you more than a single accuracy number.
- How does it handle inputs that plausibly belong to multiple categories?
- Does the "unsure" or "other" class behave correctly, or does it swallow edge cases that should be flagged?

### Extraction

- Field-level accuracy — which fields are extracted correctly, and which are consistently missed?
- False positives — does it extract fields that aren't present in the input?
- Format conformance — does the output match the expected schema, or does it drift in structure?

### RAG systems

Evaluate retrieval and generation separately before evaluating end-to-end. Conflating them makes it hard to diagnose failures.

- **Retrieval:** Are the right chunks returned for a given query? A retrieval failure can't be fixed by improving the prompt.
- **Generation:** Given the right context, does the model use it correctly? Does it stay grounded, or does it add information that wasn't in the retrieved chunks?
- **End-to-end:** Does the full system answer the question correctly? This is your integration test.

### Agents

- **Task completion rate** — does the agent finish the task? Track this over time; it degrades as prompts, tools, and model versions change.
- **Step correctness** — does it take the right steps in the right order? A task can complete incorrectly if intermediate steps are wrong.
- **Error recovery** — what happens when a tool call fails or returns unexpected output? Does the agent recover, get stuck, or take a wrong turn?

---

## Regression testing across model updates

Model providers update models. Behavior can shift between versions — things that passed before may not pass after, and new versions can introduce regressions even when the changelog says otherwise.

Run your full eval set against a new model version before migrating. Pin model versions in production so you're not surprised by mid-sprint behavior changes. Test before upgrading, not after.

---

## Further reading

- [Anthropic evals documentation](https://docs.anthropic.com/en/docs/test-and-evaluate/eval-overview) — evaluating models and building eval pipelines

---

## What's next

Once you have a working eval set, [Production Concerns](./production.md) covers how to monitor the same signals in a live system. [Safety](./safety.md) covers the specific risks to test for in production AI applications.
