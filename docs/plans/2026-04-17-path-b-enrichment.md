# Path B Enrichment Plan

> **For agentic workers:** Use superpowers:executing-plans or superpowers:subagent-driven-development to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Fill the substantive gaps in Path B (Building AI Applications) so a developer new to building with AI can go from concept to a working, production-ready understanding without leaving the guide.

**Architecture:** Four new docs (api-basics, structured-output, evals, production) fill the content gaps. Three existing docs (chatbots-101, what-could-i-build, README) get targeted edits. The new docs are written first so edits can reference them correctly. All content uses pseudocode and avoids library-specific or version-specific details.

**Content constraints (apply to every task):**
- No prescriptive tool or library recommendations unless genuinely stable (e.g., "use a schema validator" not "use Pydantic")
- No version-specific details or pricing numbers
- Pseudocode for all examples — favor concepts over syntax
- Label anything that could go stale: "Check current docs for specifics"
- Where tools are mentioned by name, frame as "examples include" not "use X"

---

## Task 1: Write `api-basics.md`

**File:** Create `03-path-b-building-ai-apps/api-basics.md`

This doc bridges the gap between "I understand chatbots conceptually" and "I can make an API call." It covers the shape of a request, the messages structure, conversation history management, and handling responses — all in pseudocode.

- [ ] **Step 1: Draft the doc**

Write `03-path-b-building-ai-apps/api-basics.md` with these sections:

```markdown
# Making Your First API Call

[intro paragraph: the API is just an HTTP call. You send a list of messages, you get a response. Everything else builds on that.]

---

## The messages structure

[explain: every call has a list of messages with roles (system, user, assistant). Show the shape:]

\`\`\`
messages = [
  { role: "system", content: "You are a helpful assistant." },
  { role: "user",   content: "What is the capital of France?" }
]
response = call_model(messages)
# → "The capital of France is Paris."
\`\`\`

[explain: system sets standing context. user is the human turn. assistant is the model's response.]

---

## Conversation history

[explain: the model has no memory between calls. You maintain history by accumulating messages:]

\`\`\`
history = [
  { role: "system", content: "You are a helpful assistant." }
]

# Turn 1
history.append({ role: "user", content: "What's the capital of France?" })
response = call_model(history)
history.append({ role: "assistant", content: response })

# Turn 2
history.append({ role: "user", content: "And Germany?" })
response = call_model(history)  # model sees both turns
\`\`\`

[explain: if you don't append previous turns, the model won't know what was already said.]

---

## The response

[explain: the response object has more than just text. You get the generated text, token counts, stop reason. Show the shape:]

\`\`\`
response = call_model(messages)

text    = response.content        # the generated text
tokens  = response.usage          # input and output token counts
reason  = response.stop_reason   # "end_turn", "max_tokens", etc.
\`\`\`

[explain: stop_reason tells you why the model stopped. "end_turn" means it finished naturally. "max_tokens" means it hit your limit — you may need to handle truncated responses.]

---

## What to set

[explain: the two settings you'll configure most:]

**max_tokens** — the maximum number of tokens to generate. Set this explicitly. If you don't, the model may generate more than you need or less than you expect.

**temperature** — how creative vs. deterministic the output is. 0 = highly deterministic (good for classification, extraction). Higher values = more varied output (good for creative tasks). Check the current API docs for the valid range.

---

## Further reading

- [Anthropic Messages API documentation](https://docs.anthropic.com/en/api/messages) — complete reference for the messages API
- [Anthropic SDK quickstarts](https://docs.anthropic.com/en/docs/initial-setup) — language-specific setup and first call

## What's next

Once you can make a call and handle a response, [Chatbots 101](./chatbots-101.md) covers how to build on top of this pattern. [Structured Output](./structured-output.md) covers how to get data back in a format your code can use.
```

- [ ] **Step 2: Self-review against constraints**

Read the draft and check:
- Any library-specific imports or syntax? Replace with pseudocode.
- Any version-specific details or pricing? Remove or label as "check current docs."
- Any prescriptive tool recommendations? Soften to "examples include."
- Does every section earn its place — no padding?

- [ ] **Step 3: Commit**

```bash
git add 03-path-b-building-ai-apps/api-basics.md
git commit -m "docs: add api-basics doc to Path B"
```

---

## Task 2: Write `structured-output.md`

**File:** Create `03-path-b-building-ai-apps/structured-output.md`

Structured output is mentioned throughout the section but never explained. This doc covers why you need it, how to request it, how to validate it, and what breaks when you don't.

- [ ] **Step 1: Draft the doc**

Write `03-path-b-building-ai-apps/structured-output.md` with these sections:

```markdown
# Structured Output

[intro: model output is text. Most applications need data — a category, a score, a list of extracted fields. Structured output is how you bridge that gap.]

---

## Why this matters

[explain: if you ask "is this a bug or a feature request?" the model might say "This appears to be a bug report" — which is hard to parse. Ask for JSON with a specific schema and you get something your code can act on. The more structured the output, the easier it is to validate and the less your application logic has to guess.]

---

## How to request it

[explain: describe the schema you want in the prompt, and ask explicitly for JSON. Don't rely on the model inferring structure.]

\`\`\`
prompt = """
Classify the following support ticket.

Return a JSON object with this exact structure:
{
  "category": "bug" | "feature_request" | "question",
  "priority": "low" | "medium" | "high",
  "confidence": "low" | "medium" | "high"
}

Return only the JSON object. No explanation.

Ticket: {ticket_text}
"""
\`\`\`

[explain: "return only the JSON" reduces the chance of the model wrapping the output in prose. Some model APIs have a native JSON mode that enforces this at the protocol level — check current docs for your provider.]

---

## Always validate

[explain: models can produce malformed JSON, missing fields, or values outside the expected set. Validate before you use it.]

\`\`\`
response_text = call_model(prompt)

try:
  data = parse_json(response_text)
  validate_against_schema(data, expected_schema)
except ValidationError:
  # retry, fall back to a default, or surface to a human
\`\`\`

[explain: don't assume the output is valid just because the model usually gets it right. The one time it doesn't, your application breaks or acts on bad data.]

---

## Common patterns

**Extraction** — pull specific fields out of unstructured text (a document, an email, a support ticket). Define the exact fields and types you want.

**Classification** — assign a label from a defined set. Include the set of valid values in the prompt. Include an "unsure" or "other" class so the model has a legitimate way to express uncertainty.

**Decisions with reasoning** — ask the model to return both a decision and a brief rationale. The rationale is useful for auditing and for debugging when the decision is wrong.

\`\`\`
{
  "action": "escalate" | "resolve" | "needs_more_info",
  "reason": "string"
}
\`\`\`

---

## Failure modes

**Malformed JSON** — the model wraps the output in markdown code fences, adds a preamble, or produces subtly invalid JSON. Strip fences before parsing; validate after.

**Values outside the schema** — the model invents a category not in your list, or uses a different casing. Validate strictly. If you accept anything that looks close, you'll miss errors.

**Missing fields** — the model omits an optional-seeming field. Define all fields as required in your schema unless you explicitly want them optional.

---

## What's next

Structured output is the foundation for [ticket triage](./what-could-i-build.md#ticket-triage--classification), [document extraction](./what-could-i-build.md#document-summarization-or-extraction), and anything else where model output drives application logic.
```

- [ ] **Step 2: Self-review against constraints**

Check: no library-specific validators named (Pydantic, Zod, etc.) — use "validate against a schema" language. No version-specific JSON mode details — direct to "check current docs." Does validation section make the stakes clear without being alarmist?

- [ ] **Step 3: Commit**

```bash
git add 03-path-b-building-ai-apps/structured-output.md
git commit -m "docs: add structured-output doc to Path B"
```

---

## Task 3: Write `evals.md`

**File:** Create `03-path-b-building-ai-apps/evals.md`

The most important missing topic. Covers what makes AI testing different, the spectrum from manual to automated, and common eval patterns by application type.

- [ ] **Step 1: Draft the doc**

Write `03-path-b-building-ai-apps/evals.md` with these sections:

```markdown
# Evals

[intro: AI systems don't pass or fail the way traditional software does. A function either returns the right value or it doesn't. A model response can be mostly right, right in the wrong format, confidently wrong, or right for the wrong reason. Evals are how you make "good enough" measurable.]

---

## Why this is different

[explain: unit tests check deterministic behavior. AI output is probabilistic — the same input can produce different outputs on different runs. You're testing for properties across a distribution of outputs, not exact values. And the "correct" answer is often a matter of degree — a response can be partially right, right in tone but wrong in content, or right today but wrong after a model update.]

---

## The spectrum

**Manual spot-checking** — read outputs, judge quality, look for failure patterns. This is where you start. It's slow and doesn't scale, but it builds intuition you can't get any other way.

**Golden set testing** — a curated set of inputs with known expected outputs. You run your application against the full set and check whether the outputs meet your criteria. The golden set is your regression suite.

**LLM-as-judge** — use a model to evaluate outputs from your application. Useful for properties that are hard to specify precisely (tone, helpfulness, completeness). Define a rubric and have the evaluator model score against it. This is faster than human review at scale but introduces its own failure modes — the judge can be wrong too.

**Automated metrics** — for structured outputs, classification, and extraction, you can measure precision, recall, and schema conformance automatically. These are the cheapest and most reliable evals to run continuously.

---

## Building a test set

[explain: start with real inputs from real usage whenever possible. Synthetic inputs miss the distribution of what users actually ask. Collect failure cases — every time something goes wrong, add it to the test set. A good test set grows from real problems.]

A useful test set for most applications includes:
- Typical inputs (the common case)
- Edge cases (unusual phrasing, missing information, ambiguous intent)
- Adversarial inputs (attempts to confuse or manipulate the model)
- Known failure cases (things that went wrong in the past)

---

## Eval patterns by application type

**Chatbots and Q&A**
- Does the response answer the question that was asked?
- Is it grounded in the provided context, or does it hallucinate?
- Does it correctly decline when the answer isn't in the context?
- Is the fallback behavior correct when retrieval fails?

**Classification and triage**
- Precision and recall per category
- Confusion matrix — which categories does the model mix up?
- How does it handle inputs that belong to multiple categories?
- Does the "unsure" class behave correctly?

**Extraction**
- Field-level accuracy — which fields are extracted correctly vs. missed?
- False positives — does it extract fields that aren't present?
- Format conformance — does the output match the expected schema?

**RAG systems** (evaluate retrieval and generation separately)
- Retrieval: are the right chunks returned for a given query?
- Generation: given the right context, does the model use it correctly?
- End-to-end: does the full system answer the question correctly?

**Agents**
- Task completion rate — does the agent finish the task?
- Step correctness — does it take the right steps in the right order?
- Error recovery — what happens when a tool call fails?

---

## Regression testing across model updates

[explain: model providers update models. Behavior can shift between versions. Before migrating to a new model version, run your full eval set against it. What passed before may not pass now. Pin model versions in production and test before upgrading.]

---

## Further reading

- [Anthropic evals documentation](https://docs.anthropic.com/en/docs/test-and-evaluate/eval-tool) — current guidance on building evaluations

## What's next

Once you have a working eval set, [Safety](./safety.md) covers the specific risks to test for in production AI applications.
```

- [ ] **Step 2: Self-review against constraints**

Check: no specific eval frameworks named without "examples include" framing. Is the "LLM-as-judge" section honest about its limitations? Does the test-set guidance feel practical rather than aspirational?

- [ ] **Step 3: Commit**

```bash
git add 03-path-b-building-ai-apps/evals.md
git commit -m "docs: add evals doc to Path B"
```

---

## Task 4: Write `production.md`

**File:** Create `03-path-b-building-ai-apps/production.md`

Covers the operational concerns that appear the moment you try to ship: streaming, prompt caching, token costs, rate limits, error handling, and monitoring.

- [ ] **Step 1: Draft the doc**

Write `03-path-b-building-ai-apps/production.md` with these sections:

```markdown
# Production Concerns

[intro: the gap between "this works in a notebook" and "this works in production" is where most AI projects get stuck. This doc covers the operational concerns that show up when real users are making real requests.]

---

## Streaming

[explain: by default, the model generates the full response before returning it. For short responses this is fine. For long ones, users see nothing for seconds, then get everything at once. Streaming sends tokens as they're generated — the user sees the response appearing in real time.]

Streaming is almost always the right choice for chat interfaces. It makes the application feel responsive even when the model is slow.

Check the current API docs for how to enable streaming in your language and framework — the pattern varies but the concept is the same: instead of waiting for a complete response, you process chunks as they arrive.

---

## Prompt caching

[explain: if your prompt has a large static section — a system prompt, a body of documents, a code file — you're paying to process that content on every request. Prompt caching stores that content so subsequent requests only pay for what's new.]

Prompt caching is most valuable when:
- Your system prompt is long and rarely changes
- You're doing multiple requests against the same document or context
- You're running evals against a fixed dataset

Check current API docs for caching specifics — availability, cache lifetime, and how to opt in vary by provider and model.

---

## Token costs and context economics

[explain: you pay for input tokens and output tokens separately. Input tokens (everything you send) are cheaper than output tokens (everything the model generates). Context window size determines how much you can send — but sending more costs more and can slow responses.]

A few practical principles:

**Don't send what you don't need.** Every token in your prompt is a cost. Trim context aggressively before it reaches the model. In RAG systems, retrieved chunks that aren't relevant still cost tokens.

**Output length is expensive.** If you're generating large outputs at volume, it matters. Use `max_tokens` to cap runaway generation.

**Context window pressure affects quality.** A very long prompt isn't just expensive — it can hurt response quality. Models attend less reliably to content buried in a long context. Keep prompts focused.

---

## Rate limits and retry logic

[explain: APIs have rate limits — requests per minute, tokens per minute. Hit a limit and you get a 429 error. In production you need to handle this gracefully.]

Basic retry pattern:

\`\`\`
max_retries = 3
for attempt in range(max_retries):
  try:
    response = call_model(messages)
    return response
  except RateLimitError:
    wait(exponential_backoff(attempt))
  except ServerError:
    wait(exponential_backoff(attempt))

raise MaxRetriesExceeded()
\`\`\`

[explain: exponential backoff — waiting longer between each retry — is important. Immediately retrying a rate-limited request usually just hits the limit again.]

---

## Error handling

[explain: model APIs can fail in ways that aren't your fault. The model provider has an outage. Your request times out. The model returns an unexpected stop reason. Design for failure.]

Common failure modes to handle:
- **Rate limit (429)** — retry with backoff
- **Server error (5xx)** — retry with backoff, alert if persistent
- **Timeout** — set a reasonable timeout; retry once; fall back gracefully
- **Malformed response** — validate output before using it (see [Structured Output](./structured-output.md))
- **stop_reason: max_tokens** — the response was cut off; decide whether to retry with higher limit or handle truncation

Always have a fallback. What does the user see if the model is unavailable? A degraded experience is better than a crash.

---

## Monitoring

[explain: in production, you need visibility into what's happening. AI systems fail silently — the model returns something, it's just wrong — and you won't know without monitoring.]

What to log:
- Input and output token counts (for cost tracking)
- Latency per request
- Stop reasons (high max_tokens rate signals truncation problems)
- Structured output validation failures
- Retrieval quality signals for RAG systems (did retrieval find relevant chunks?)

What to alert on:
- Error rate above baseline
- Latency spikes
- Unusual stop reason distributions
- Output validation failure rate increasing

[explain: don't log raw user messages containing PII without appropriate access controls and retention policies — see [Safety](./safety.md).]

---

## Further reading

- [Anthropic API reference](https://docs.anthropic.com/en/api/getting-started) — rate limits, error codes, streaming, caching specifics
- [Anthropic prompt caching guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)

## What's next

[Safety](./safety.md) covers the security and reliability concerns that complement everything in this doc.
```

- [ ] **Step 2: Self-review against constraints**

Check: no specific pricing numbers. Rate limit numbers not hardcoded (they change). Caching section defers to "check current docs" for specifics. Does the monitoring section give concrete enough guidance without being tool-prescriptive?

- [ ] **Step 3: Commit**

```bash
git add 03-path-b-building-ai-apps/production.md
git commit -m "docs: add production concerns doc to Path B"
```

---

## Task 5: Edit `chatbots-101.md`

**File:** Modify `03-path-b-building-ai-apps/chatbots-101.md`

Add a brief pseudocode example to "The basic anatomy" section showing the API call in practice, and add a link to `api-basics.md` in "Further reading."

- [ ] **Step 1: Add pseudocode example to "The basic anatomy" section**

After the paragraph ending "Most of the work is in what you put in the system prompt..." add:

```markdown
Here's what that looks like in code:

\`\`\`
messages = [
  { role: "system",    content: "You are a support assistant for Acme Co." },
  { role: "user",      content: "What's your return policy?" },
  { role: "assistant", content: "We accept returns within 30 days..." },
  { role: "user",      content: "What if I don't have the original packaging?" }
]

response = call_model(messages)
# → "If you no longer have the original packaging..."
\`\`\`

For a full walkthrough of the API call structure, see [API Basics](./api-basics.md).
```

- [ ] **Step 2: Add link to Further reading**

In the "Further reading" section, add:
```markdown
- [API Basics](./api-basics.md) — the shape of a request, conversation history, and handling responses
```

- [ ] **Step 3: Commit**

```bash
git add 03-path-b-building-ai-apps/chatbots-101.md
git commit -m "docs: add pseudocode example and api-basics link to chatbots-101"
```

---

## Task 6: Edit `what-could-i-build.md`

**File:** Modify `03-path-b-building-ai-apps/what-could-i-build.md`

Add a fine-tuning entry that honestly sets expectations: fine-tuning is rarely the first answer, prompting almost always is.

- [ ] **Step 1: Add fine-tuning section**

Add before "Where to start if you're new to this":

```markdown
## Fine-tuning

**What it is:** Training a model on your own dataset to adjust its behavior, style, or domain knowledge — beyond what prompting alone can achieve.

**The core pattern:** Prepare a dataset of input/output pairs that demonstrate the behavior you want, submit it for fine-tuning, and deploy the resulting model.

**When it's the right answer:**
- You have hundreds or thousands of high-quality examples of the exact behavior you want
- You need consistent style or format that's difficult to specify in a prompt
- You're doing high-volume inference and a smaller, specialized model would reduce cost and latency
- You've already exhausted what prompting and few-shot examples can do

**When it's not the right answer (most of the time):**
Fine-tuning is expensive, slow to iterate on, and requires a lot of good data. Before going there, make sure you've tried: a detailed system prompt, few-shot examples in the prompt, structured output constraints, and RAG for domain knowledge. Most gaps that look like fine-tuning problems are prompting problems.

**Start here:** [Anthropic fine-tuning documentation](https://docs.anthropic.com/en/docs/build-with-claude/fine-tuning) — check current availability, as fine-tuning support varies by model.
```

- [ ] **Step 2: Commit**

```bash
git add 03-path-b-building-ai-apps/what-could-i-build.md
git commit -m "docs: add fine-tuning entry to what-could-i-build"
```

---

## Task 7: Update `README.md` and cross-links

**Files:** Modify `03-path-b-building-ai-apps/README.md`

Add the four new docs to the nav. Add cross-links to `approaches/context-engineering.md` and `approaches/harness-engineering.md`.

- [ ] **Step 1: Update "What this path covers" nav**

Add the new entries in logical order (api-basics before chatbots, structured-output after chatbots, evals and production before safety):

```markdown
- **[API Basics](./api-basics.md)** — the shape of an API call, conversation history, and handling responses
- **[Chatbots 101](./chatbots-101.md)** — how they work, what makes them work well, when they're the right answer
- **[RAG and vectors](./rag-and-vectors.md)** — retrieval-augmented generation, embeddings, and vector databases
- **[MCP and tools](./mcp-and-tools.md)** — giving models access to external data and actions
- **[Agentic systems](./agentic-systems.md)** — multi-agent patterns, orchestration, LangGraph
- **[Structured output](./structured-output.md)** — getting reliable structured data back from a model
- **[Evals](./evals.md)** — testing AI features, building a golden set, regression testing across model updates
- **[Production concerns](./production.md)** — streaming, caching, costs, rate limits, error handling, monitoring
- **[Safety](./safety.md)** — prompt injection, data handling, output validation, and what to think about before you ship
```

- [ ] **Step 2: Add cross-links section**

Add before "Before you start":

```markdown
## Going deeper

Once you're comfortable with the core patterns, these docs from the [Approaches](../approaches/) section are directly relevant to production AI work:

- **[Context Engineering](../approaches/context-engineering.md)** — advanced strategies for managing what the model sees and when
- **[Harness Engineering](../approaches/harness-engineering.md)** — building reliable feedback infrastructure for agentic systems
```

- [ ] **Step 3: Commit**

```bash
git add 03-path-b-building-ai-apps/README.md
git commit -m "docs: update Path B README with new docs and cross-links to approaches"
```

---

## Self-Review

**Spec coverage check:**
- api-basics.md → Task 1 ✓
- structured-output.md → Task 2 ✓
- evals.md → Task 3 ✓
- production.md → Task 4 ✓
- chatbots-101 pseudocode + link → Task 5 ✓
- what-could-i-build fine-tuning entry → Task 6 ✓
- README nav + cross-links to approaches/ → Task 7 ✓

**Placeholder scan:** No TBDs. All section content is drafted in full. Links are real paths to real files (new or existing).

**Consistency check:** All new docs follow the same pattern — intro, sections, further reading, what's next. All pseudocode uses the same conventions (dict literals, snake_case, `call_model()` as the abstract API call).
