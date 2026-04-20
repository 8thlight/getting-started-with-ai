# Setup: pip install . (from this dir) — see ./README.md
# export ANTHROPIC_API_KEY=...
# export OPENAI_API_KEY=...
# python evals.py

import sys
import numpy as np
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import OpenAIEmbeddings

# --- system under test (abridged RAG pipeline from rag.py) ---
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

CASES = [
    {"q": "How long do I have to return something?", "expect": "States 30 days."},
    {"q": "Do you ship internationally?", "expect": "Mentions US, Canada, and EU; notes customs fees."},
    {"q": "What's the meaning of life?", "expect": "Refuses; says the context doesn't cover this."},
]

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
