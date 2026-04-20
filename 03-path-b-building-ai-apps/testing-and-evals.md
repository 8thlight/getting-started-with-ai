# Testing and Evals

Testing AI applications is not the same as testing other software. The system under test is non-deterministic — the same input can produce different outputs across runs, models, or even time of day. "Correct" is fuzzy: an answer can be technically right, the right shape, the right tone, and still be the wrong answer for the user. And ground truth is expensive to produce — somebody has to write it, somebody has to keep it accurate as the product evolves.

The pattern most teams converge on is to run tests at three layers, each cheaper and faster than the last. Use them in order: cheap deterministic checks first, semantic checks only when the deterministic ones pass, regression sweeps when prompts or models change.

---

## The three layers

**Contract tests — no LLM call.** Verify the things that are deterministic regardless of what the model says. Tool input/output schemas. Whether the right documents got retrieved by your RAG layer (independent of how the model phrased the answer). Whether the prompt assembled correctly given the inputs. These tests run in milliseconds, cost nothing, and catch the bugs that would otherwise hide behind plausible-sounding output.

**LLM-as-judge evals — real model output, scored by a second model.** When the question is "is this answer good?", you need a model to read it. You write a rubric, run the system, then ask another model (or the same model with a different prompt) to score against the rubric. Slow and costs tokens, but the only way to catch semantic regressions — the answer that's now technically correct but suddenly defensive, or factually right but missing the actionable nudge that used to be there.

**Fixed Q&A regression suites — pinned input/output pairs.** Once you know what good looks like for a set of representative inputs, freeze them. Re-run when you change the prompt, swap the model, update retrieval, or refactor the pipeline. The point isn't to catch new bugs — it's to know immediately when you've broken something that was working.

A useful rule: every bug you fix in production becomes a regression case. The eval suite grows with your understanding of where the system can go wrong.

---

## What to eval

The temptation is to eval the model. Don't. Eval the *behavior of your system* — the prompt + retrieval + tools + post-processing as one unit. The model is a component you mostly don't control; the system is what you ship.

Useful things to eval:
- **Refusal behavior** — does it say "I don't know" when the context doesn't cover the question, instead of hallucinating?
- **Format adherence** — does structured output match the schema?
- **Tone and persona** — is the assistant still on-brand after your last prompt change?
- **Tool selection** — does the agent pick the right tool for the right question?
- **Specific failure modes** — anything you've seen go wrong before.

Useless things to eval:
- "Is this answer good in general." Too vague — the judge will rate everything 4/5.
- Anything that depends on world knowledge the model trivially has. You're not testing the model's training data, you're testing your wiring.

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

## A starter you can run

A minimal LLM-as-judge eval harness over the RAG pipeline from [RAG and Vectors](./rag-and-vectors.md). Three cases: two should answer in-context, one should refuse. The harness runs the system, asks Claude to grade each answer against an expected behavior, and reports pass/fail. Setup is at the top. Or run it directly: [`starters/evals.py`](./starters/evals.py).

```python
# pip install langchain langchain-anthropic langchain-openai numpy
# export ANTHROPIC_API_KEY=...
# export OPENAI_API_KEY=...
# python evals.py

import sys
import numpy as np
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import OpenAIEmbeddings

# --- system under test (abridged RAG pipeline from rag-and-vectors.md) ---
DOCS = [
    "Returns are accepted within 30 days of purchase if items are unused and in original packaging.",
    "Standard shipping takes 3-5 business days. Expedited shipping is 1-2 business days for an extra $15.",
    "We ship to the US, Canada, and the EU. International orders may incur customs fees handled by the recipient.",
]
embedder = OpenAIEmbeddings(model="text-embedding-3-small")
doc_vecs = np.array(embedder.embed_documents(DOCS))
model = ChatAnthropic(model="claude-sonnet-4-6")

def answer(question: str) -> str:
    q_vec = np.array(embedder.embed_query(question))
    sims = doc_vecs @ q_vec / (np.linalg.norm(doc_vecs, axis=1) * np.linalg.norm(q_vec))
    top = [DOCS[i] for i in np.argsort(sims)[-2:][::-1]]
    prompt = "Answer using only the context. If the context doesn't cover it, say so.\n\nContext:\n- " + "\n- ".join(top) + f"\n\nQuestion: {question}"
    return model.invoke([SystemMessage(content="You answer strictly from provided context."), HumanMessage(content=prompt)]).content

# --- eval cases (the spec for the system under test) ---
CASES = [
    {"q": "How long do I have to return something?", "expect": "States 30 days."},
    {"q": "Do you ship internationally?", "expect": "Mentions US, Canada, and EU; notes customs fees."},
    {"q": "What's the meaning of life?", "expect": "Refuses; says the context doesn't cover this."},
]

# --- LLM-as-judge ---
judge = ChatAnthropic(model="claude-sonnet-4-6")
RUBRIC = "You are a strict grader. Given a question, expected behavior, and actual answer, reply on the first line with exactly PASS or FAIL, then a one-sentence reason on the next line."

def grade(q: str, expect: str, actual: str) -> tuple[str, str]:
    out = judge.invoke([
        SystemMessage(content=RUBRIC),
        HumanMessage(content=f"Question: {q}\nExpected: {expect}\nActual: {actual}"),
    ]).content.strip().splitlines()
    verdict = "PASS" if out[0].strip().upper().startswith("PASS") else "FAIL"
    reason = out[1] if len(out) > 1 else ""
    return verdict, reason

fails = 0
for c in CASES:
    actual = answer(c["q"])
    verdict, reason = grade(c["q"], c["expect"], actual)
    snippet = actual[:120] + ("..." if len(actual) > 120 else "")
    print(f"[{verdict}] {c['q']}\n  expected: {c['expect']}\n  actual:   {snippet}\n  reason:   {reason}\n")
    fails += verdict == "FAIL"

print(f"{len(CASES) - fails}/{len(CASES)} passed")
sys.exit(1 if fails else 0)
```

**What it shows:** A complete pattern — fixture-driven cases, real system call, LLM-as-judge with a rubric, pass/fail summary, non-zero exit on failure (so it slots into CI). The `expect` field on each case is the spec; if you change the system and a case starts failing, you have a real conversation to have with yourself about whether the change was intentional.

**What it doesn't:** Multiple judges (a single judge can be biased — for production-grade evals, run two and require agreement, or use a stronger model than the one being tested). Cost tracking. Snapshot diffs across runs. A real test framework like `pytest` (this is a script — promote it to `pytest` once you have a few suites). Stratified sampling — three cases is a smoke test, not coverage.

**Try next:** Add a fourth case that *should* fail, and watch the harness catch it. Then change the system prompt to "you may answer from general knowledge if the context is unhelpful" and watch all your refusal cases fail — that's the eval suite earning its keep.

---

## Further reading

- [Anthropic evals documentation](https://docs.anthropic.com/en/docs/test-and-evaluate/eval-overview) — evaluating models and building eval pipelines
- [Anthropic's evaluation cookbook](https://github.com/anthropics/anthropic-cookbook/tree/main/misc) — patterns for production evals
- [LangSmith](https://docs.smith.langchain.com/) — managed eval and observability if you outgrow scripts

---

## What's next

Once you trust your eval suite, you can move faster on the things you were previously afraid to touch — system prompts, model versions, retrieval strategy. That's the real payoff: tests that let you change the system without holding your breath.

Once you have a working eval set, [Production Concerns](./production.md) covers how to monitor the same signals in a live system. [Safety](./safety.md) covers the specific risks to test for in production AI applications.
