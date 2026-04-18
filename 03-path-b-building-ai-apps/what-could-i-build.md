# What Could I Build?

A map of common AI application patterns — what they are, what they involve technically, and where to start. Pick the one that matches what you're trying to do.

---

## Chatbot / Q&A over your own content

**What it is:** A conversational interface that answers questions using a specific body of content — product docs, internal knowledge bases, support articles, codebases, legal documents.

**The core pattern:** RAG (Retrieval-Augmented Generation). You embed your documents, store them in a vector database, retrieve relevant chunks at query time, and include them in the prompt. The model answers based on what it's given rather than what it was trained on.

**Key concepts:** [RAG](../GLOSSARY.md#rag-retrieval-augmented-generation), [embeddings](../GLOSSARY.md#embedding), [vector database](../GLOSSARY.md#vector-database), [grounding](../GLOSSARY.md#grounding)

**What you'll need:**
- An embedding model (Anthropic, OpenAI, or open source)
- A vector database (Pinecone, pgvector, Chroma, Weaviate)
- An ingestion pipeline to embed and store your documents
- A retrieval step that runs at query time
- A prompt that includes retrieved content and instructions for how to use it

**Start here:** [Chatbots 101](./chatbots-101.md), [RAG and Vectors](./rag-and-vectors.md)

---

## Code reviewer

**What it is:** An automated reviewer that reads diffs or pull requests and surfaces issues — bugs, style violations, security concerns, missing tests, architectural drift.

**The core pattern:** Tool use + structured output. The model reads the diff, applies a set of review criteria, and returns structured feedback. Can run as a GitHub Action, a CI step, or a Claude Code hook.

**Key concepts:** [tool use](../GLOSSARY.md#tool-use), [prompt engineering](../GLOSSARY.md#prompt-engineering), [MCP](../GLOSSARY.md#mcp-model-context-protocol)

**What you'll need:**
- Access to the diff or PR (GitHub API, `git diff`, or MCP)
- A well-designed review prompt with explicit criteria
- A structured output format so results are parseable
- A delivery mechanism (comment on PR, Slack message, CI annotation)

**Review quality depends on prompt specificity.** Vague criteria produce vague feedback. Specific criteria ("flag any database query inside a loop," "require error handling on all async functions") produce actionable feedback.

**Start here:** [MCP and Tools](./mcp-and-tools.md), the code review prompt in [Prompts](../01-foundations/prompts/README.md)

---

## Document summarization or extraction

**What it is:** A pipeline that reads documents — PDFs, contracts, reports, emails — and extracts or summarizes specific information.

**The core pattern:** Direct API call with structured output. For short documents, pass the full text. For long ones, chunk and summarize in passes, or use RAG if you need to query across many documents.

**Key concepts:** [context window](../GLOSSARY.md#context-window), [grounding](../GLOSSARY.md#grounding), [RAG](../GLOSSARY.md#rag-retrieval-augmented-generation)

**What you'll need:**
- A document ingestion step (PDF parsing, OCR if needed)
- A prompt that specifies exactly what to extract and in what format
- Output validation — models can miss fields or hallucinate values
- Consideration for what happens when the document doesn't contain what you're looking for

**Extraction tasks are more reliable than summarization.** The more structured the output format, the easier it is to validate.

**Start here:** [RAG and Vectors](./rag-and-vectors.md) for multi-document cases

---

## Ticket triage / classification

**What it is:** A pipeline that reads incoming items — support tickets, bug reports, feature requests, alerts — and classifies, routes, or prioritizes them.

**The core pattern:** Classification with structured output. The model reads the item, applies a taxonomy, and returns a category, priority, or routing decision. Can run as a webhook, a queue consumer, or a scheduled job.

**Key concepts:** [prompt engineering](../GLOSSARY.md#prompt-engineering), [tool use](../GLOSSARY.md#tool-use), [hallucination](../GLOSSARY.md#hallucination)

**What you'll need:**
- A clear taxonomy with definitions for each category
- Example items for each category (few-shot examples in the prompt)
- Structured output so the classification is parseable
- A fallback for low-confidence classifications — don't route everything automatically

**Classification is reliable with a well-designed fallback.** Include "unsure" as a valid output class.

**Start here:** [API Basics](./api-basics.md) for the API fundamentals, [Chatbots 101](./chatbots-101.md) for the broader pattern

---

## Recommendation engine

**What it is:** A system that suggests relevant items — content, products, people, resources — based on user behavior, preferences, or context.

**The core pattern:** Embeddings for semantic similarity, optionally combined with an LLM for explanation or personalization. You embed your items and user context, retrieve the most similar items, and optionally use a model to rank or explain the results.

**Key concepts:** [embedding](../GLOSSARY.md#embedding), [vector database](../GLOSSARY.md#vector-database), [RAG](../GLOSSARY.md#rag-retrieval-augmented-generation)

**What you'll need:**
- Embeddings for your item catalog
- User context to embed at query time (history, preferences, current session)
- A vector search to retrieve candidates
- Optionally, a ranking or explanation step using a model

**Start with pure embedding similarity.** Add LLM ranking or explanation only if testing shows it improves results — it adds latency and cost.

**Start here:** [RAG and Vectors](./rag-and-vectors.md)

---

## Autonomous agent / workflow automation

**What it is:** A system where an AI agent takes a sequence of actions to accomplish a goal — researching, writing, executing code, calling APIs, opening PRs, sending messages — without a human in the loop for every step.

**The core pattern:** Agent loop with tools. The model decides what to do next, calls a tool, observes the result, and continues until the task is done or it needs human input.

**Key concepts:** [agent](../GLOSSARY.md#agent--agentic-workflow), [tool use](../GLOSSARY.md#tool-use), [MCP](../GLOSSARY.md#mcp-model-context-protocol), [LangGraph](../GLOSSARY.md#langgraph)

**What you'll need:**
- A clear task definition with explicit scope and success criteria
- Tools the agent can call (APIs, file system, databases, external services)
- Human checkpoints for decisions with significant consequences
- Logging and observability — agentic systems fail in non-obvious ways
- A way to stop and recover if something goes wrong

**Agentic systems fail in non-obvious ways.** Build incrementally — start with a single-step tool call, get that right, then chain steps. Read [Safety](./safety.md) before you deploy anything with real-world side effects.

**Start here:** [Agentic Systems](./agentic-systems.md), [MCP and Tools](./mcp-and-tools.md)

---

## Fine-tuning

Fine-tuning trains a model on your own dataset to adjust its behavior, style, or domain knowledge beyond what prompting can achieve.

**When it's the right answer:**
- You have hundreds or thousands of high-quality examples of the exact behavior you want
- You need consistent style or format that's difficult to specify in a prompt
- You're doing high-volume inference and a smaller, specialized model would reduce cost and latency
- You've exhausted what prompting and few-shot examples can do

**When it's not (most of the time):**
Fine-tuning is expensive, slow to iterate on, and requires a lot of good data. Most gaps that look like fine-tuning problems are prompting problems. Before going there, try: a detailed system prompt, few-shot examples in the prompt, structured output constraints, and RAG for domain knowledge.

**Start here:** [Anthropic fine-tuning documentation](https://docs.anthropic.com/en/docs/build-with-claude/fine-tuning) — check current availability, as fine-tuning support varies by model.

---

## Where to start if you're new to this

If you're new to building with AI, start with the chatbot or document summarizer — they require the least infrastructure. You need an API key, a prompt, and a way to call the API. RAG and agentic patterns are more involved: RAG requires an embedding model, a vector database, and an ingestion pipeline; agents require careful tool design, error handling, and safety considerations. Get comfortable with the basics before layering in that complexity.

---

## Something else

These patterns cover a lot of ground but not everything. If what you're building doesn't fit neatly into one of the above, the underlying question is the same: what does the model need to see to do this well, and what do you need to do with its output?

Start with the [Glossary](../GLOSSARY.md) to make sure you have the vocabulary, then bring your specific problem to #ai-explorers.
