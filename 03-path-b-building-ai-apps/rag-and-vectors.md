# RAG and Vectors

RAG (Retrieval-Augmented Generation) is the pattern for giving a model access to a large body of knowledge without baking it into the model through fine-tuning. You store your content separately, retrieve relevant pieces at query time, and include them in the prompt. The model answers based on what it's given.

It's the pattern behind most AI applications that need to work with specific or frequently updated information.

---

## The problem RAG solves

A model's knowledge is frozen at training time. It doesn't know about your product docs, your internal codebase, your customer data, or anything that happened after its training cutoff. You could put all of that in the system prompt — but context windows have limits, that gets expensive fast, and most of it won't be relevant to any given query.

RAG solves this by fetching only what's relevant, when it's relevant. The model has focused context rather than a dump of everything.

---

## How it works

**1. Ingestion** — you process your documents and store them in a way that makes them retrievable by meaning, not just keyword match.

- Split documents into chunks
- Embed each chunk — convert it into a vector that captures its semantic meaning
- Store the vectors in a vector database alongside the original text

**2. Retrieval** — at query time, you find the chunks most relevant to what the user asked.

- Embed the user's query using the same embedding model
- Search the vector database for chunks with similar vectors
- Return the top results

**3. Generation** — pass the retrieved chunks to the model along with the query.

- Include the retrieved content in the prompt
- The model generates a response grounded in that content
- Optionally return source citations so users can verify

---

## Embeddings

An embedding is a vector — a list of numbers — that represents the meaning of a piece of text. The key property: similar meanings produce similar vectors. "How do I reset my password?" and "account recovery steps" will have vectors close to each other in the embedding space, even though they share no words.

This is what makes semantic search work — unlike keyword search, you're finding chunks that mean something similar to the query, not just ones that use the same words.

Embedding models are separate from generation models. Anthropic recommends Voyage AI for embeddings; OpenAI and various open source options are also widely used. The embedding model you use for ingestion and the one you use at retrieval time must be the same — vectors from different models aren't comparable.

---

## Vector databases

A vector database stores embeddings and supports efficient similarity search. Regular databases search by exact match; vector databases search by proximity in embedding space.

Common options include pgvector (a Postgres extension, good if you're already on Postgres), Pinecone (managed), Chroma (good for local prototyping), Weaviate, and Qdrant. The right choice depends on your infrastructure, scale, and operational appetite more than any fundamental difference between them.

---

## Chunking

How you split documents into chunks matters. Smaller chunks are more precise in retrieval but lose surrounding context. Larger chunks preserve context but return more irrelevant content alongside what you need. Split on natural boundaries — paragraphs, sections — rather than fixed token counts. Natural boundaries include paragraph breaks, section headers, and bullet points. Avoid splitting mid-sentence just because you hit a token limit.

Storing metadata alongside chunks (document title, date, section, URL) lets you filter before or after retrieval, and powers source citations.

---

## Retrieval quality

Retrieval quality is often where RAG systems underperform. A few patterns that help:

**Reranking** — use a reranker model to reorder retrieved chunks by actual relevance (adds latency). Reach for this when your initial retrieval is returning the right documents but ranking them in the wrong order — the most relevant chunk isn't making it into the top results.

**Hybrid search** — combine vector similarity with keyword search. Catches cases where exact terms matter but semantic similarity alone doesn't surface the right chunk. Use this when users frequently search for specific product names, error codes, or other precise terms that semantic search alone can miss.

**Query expansion** — generate multiple variants of the user's query and retrieve for each. Useful when users phrase things in unexpected ways, or when a single phrasing is likely to miss relevant content that a slightly different phrasing would catch.

**Filtering** — if your documents have metadata, filter before retrieving to narrow the search space. This is the cheapest improvement to reach for first — if you can filter by date, category, or document type before running vector search, do it.

---

## Failure modes to watch for

**Retrieval misses** — the right chunk exists but isn't retrieved. Usually a chunking or embedding problem. Check what's actually being retrieved for failed queries.

**Hallucination on retrieved content** — the model makes things up even with good context. More likely when retrieved content is tangentially related rather than directly relevant. Explicit grounding instructions help: "Only answer based on the provided context. If the context doesn't contain the answer, say so."

**Stale content** — your vector database has old versions of documents. You need a re-ingestion strategy when content changes.

**Context window overflow** — retrieving too many chunks eats into the space available for the conversation. Monitor how much context retrieval is consuming.

---

## Further reading

- [Anthropic embeddings guide](https://platform.claude.com/docs/en/docs/build-with-claude/embeddings)
- [Voyage AI documentation](https://docs.voyageai.com) — Anthropic's recommended embedding solution
- O'Reilly: *Building AI Agents with LLMs, RAG, and Knowledge Graphs* — available via 8th Light's O'Reilly subscription

## What's next

If you're building a chatbot on top of RAG, go back to [chatbots-101.md](./chatbots-101.md) with this as the retrieval layer. If you want to give your RAG system access to live data rather than pre-indexed documents, [mcp-and-tools.md](./mcp-and-tools.md) covers that pattern.
