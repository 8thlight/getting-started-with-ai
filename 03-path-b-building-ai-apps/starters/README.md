# Track B Starters

Five runnable Python files that mirror the inline starters in the Track B pattern docs. Clone the repo, install once, and run any of them — no copy-paste required.

## Setup

Dependencies are declared in [`pyproject.toml`](./pyproject.toml). Install once:

```bash
cd 03-path-b-building-ai-apps/starters
python3 -m venv .venv
source .venv/bin/activate
pip install .
export ANTHROPIC_API_KEY=...
export OPENAI_API_KEY=...   # only needed for rag.py and evals.py
```

The default model across all starters is `claude-sonnet-4-6`. Edit any file to swap in `claude-haiku-4-5` if you want cheaper iteration.

## Files

| File | Pattern doc | What it does |
|---|---|---|
| [`chatbot.py`](./chatbot.py) | [Chatbots 101](../chatbots-101.md) | Multi-turn CLI chatbot with conversation history via `MemorySaver` |
| [`rag.py`](./rag.py) | [RAG and Vectors](../rag-and-vectors.md) | Embed → cosine retrieve → generate over a hardcoded mini knowledge base |
| [`tools.py`](./tools.py) | [MCP and Tools](../mcp-and-tools.md) | One-tool agent (`get_weather`) using `create_agent`, prints the full message trace |
| [`agent.py`](./agent.py) | [Agentic Systems](../agentic-systems.md) | Two-tool agent that chains `search` and `calculate` with a hard `recursion_limit` |
| [`evals.py`](./evals.py) | [Testing and Evals](../testing-and-evals.md) | LLM-as-judge eval harness over the RAG pipeline; non-zero exit on failure |

## Run

```bash
python chatbot.py                                # interactive
python rag.py "Do you ship internationally?"     # one-shot
python tools.py                                  # one-shot trace
python agent.py                                  # one-shot trace
python evals.py                                  # exits 0/1 for CI
```

## Notes

- These files are intentionally self-contained — each one is the same code as the snippet in its companion doc, extracted so you can run it without copy-paste. If a doc snippet ever drifts from its file, the file is the source of truth.
- `evals.py` reproduces a slimmed RAG pipeline inline rather than importing from `rag.py`. That keeps each starter independently runnable and matches the inline-snippet shape in the docs.
- Nothing here is production code. See the "What it doesn't" line in each pattern doc for what's missing.
