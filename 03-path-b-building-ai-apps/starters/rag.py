# Setup: pip install . (from this dir) — see ./README.md
# export ANTHROPIC_API_KEY=...
# export OPENAI_API_KEY=...
# python rag.py "your question here"

import sys
import numpy as np
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import OpenAIEmbeddings
from langgraph.graph import START, StateGraph
from typing import TypedDict, List

DOCS = [
    "Returns are accepted within 30 days of purchase if items are unused and in original packaging.",
    "Standard shipping takes 3-5 business days. Expedited shipping is 1-2 business days for an extra $15.",
    "We ship to the US, Canada, and the EU. International orders may incur customs fees handled by the recipient.",
    "Order changes are only possible within 1 hour of placing the order. After that, contact support for a return.",
    "Gift cards are non-refundable but never expire and can be combined with promotional codes.",
]

embedder = OpenAIEmbeddings(model="text-embedding-3-small")
doc_vecs = np.array(embedder.embed_documents(DOCS))

model = ChatAnthropic(model="claude-sonnet-4-6")

class State(TypedDict):
    question: str
    context: List[str]
    answer: str

def retrieve(state: State) -> dict:
    q_vec = np.array(embedder.embed_query(state["question"]))
    sims = doc_vecs @ q_vec / (np.linalg.norm(doc_vecs, axis=1) * np.linalg.norm(q_vec))
    top = np.argsort(sims)[-2:][::-1]
    return {"context": [DOCS[i] for i in top]}

def generate(state: State) -> dict:
    prompt = (
        "Answer the question using only the context. If the context doesn't contain the answer, say so.\n\n"
        f"Context:\n- " + "\n- ".join(state["context"]) + f"\n\nQuestion: {state['question']}"
    )
    resp = model.invoke([SystemMessage(content="You answer strictly from provided context."), HumanMessage(content=prompt)])
    return {"answer": resp.content}

graph = StateGraph(State)
graph.add_node("retrieve", retrieve)
graph.add_node("generate", generate)
graph.add_edge(START, "retrieve")
graph.add_edge("retrieve", "generate")
app = graph.compile()

q = " ".join(sys.argv[1:]) or "How long do I have to return something?"
result = app.invoke({"question": q, "context": [], "answer": ""})
print(result["answer"])
