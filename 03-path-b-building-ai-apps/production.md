# Production

The gap between "this works in a notebook" and "this works in production" is where most AI projects get stuck. The model behaved well in testing, the prototype impressed the stakeholders — and then real users make real requests under real conditions and things break in ways the prototype never surfaced. This doc covers the operational concerns that show up when you ship.

> Code examples throughout are pseudocode — meant to illustrate the concept, not to run as-is.

---

## Streaming

By default, the model generates the full response before returning it. For short responses this is fine. For long ones, users see nothing for several seconds and then get everything at once. Streaming sends tokens as they're generated — users see the response appearing in real time.

Streaming is almost always the right choice for chat interfaces. It makes the application feel responsive even when the model is slow. A user watching text appear has a very different experience from a user staring at a spinner.

The implementation pattern varies by language and SDK, but the concept is the same: instead of waiting for a complete response, you open a connection and process chunks as they arrive. See the current API documentation for streaming specifics in your language.

---

## Prompt caching

If your prompt has a large static section — a system prompt, a body of reference documents, a code file — you're paying to process that content on every request. Prompt caching stores that content server-side so subsequent requests only pay for what's new.

Most valuable when:

- Your system prompt is long and changes infrequently
- You're making multiple requests against the same document (summarize, then extract, then classify)
- You're running evals against a fixed dataset

Availability, cache lifetime, and how to opt in vary by provider and model. See the current API documentation for specifics.

---

## Token costs and context economics

Input and output tokens are priced separately. Output tokens cost more than input tokens. Context window size determines how much you can send per request, but sending more costs more and can affect latency.

A few practical principles:

**Don't send what you don't need.** Trim context before it reaches the model. In RAG systems, retrieved chunks that aren't relevant to the query still cost tokens and can dilute the response. Be selective about what you retrieve and what you include.

**Output length is a cost lever.** Use `max_tokens` to cap runaway generation. If your use case calls for brief answers, say so in the prompt and enforce it with the parameter.

**Context window pressure can affect quality.** Models attend less reliably to content buried in a long context. Keep prompts focused. If you're stuffing the context window, consider whether you actually need all of it.

Don't hardcode pricing numbers — they change. Check the provider's pricing page for current rates, and factor in prompt caching savings when comparing options.

---

## Rate limits and retry logic

APIs have rate limits — requests per minute, tokens per minute, or both. Hit a limit and you get a rate limit error. In low-volume development this rarely comes up, but in production with concurrent users it will.

Handle rate limit errors gracefully with exponential backoff: wait before retrying, and wait longer with each subsequent retry. Immediately retrying a rate-limited request usually just hits the limit again and makes things worse.

Apply the same pattern to server errors (5xx). A brief outage or overloaded server will often resolve on its own within seconds.

```
max_attempts = 4
delay = 1  // seconds

attempt = 0
while attempt < max_attempts
    response = call_api(request)

    if response.status == "ok"
        return response

    if response.status == "rate_limit" or response.status == "server_error"
        if attempt == max_attempts - 1
            raise Exception("max retries exceeded")
        sleep(delay)
        delay = delay * 2  // exponential backoff
        attempt = attempt + 1
        continue

    raise Exception("unrecoverable error: " + response.status)
```

Set a cap on maximum delay — unbounded backoff can leave users waiting indefinitely. Four attempts with delays of 1s, 2s, 4s is a reasonable starting point for most applications.

---

## Error handling

The model API can fail in ways that aren't your fault. Design for failure.

**Rate limit error** — retry with exponential backoff as above.

**Server error (5xx)** — retry with backoff. If errors persist beyond your retry budget, alert on it; a sustained 5xx rate signals an outage, not transient noise.

**Timeout** — set a reasonable request timeout. If the model is taking 30 seconds, something is wrong. Retry once; if it times out again, fall back gracefully.

**Malformed response** — validate output before using it. Models can and do return content that doesn't match the format you asked for. See [Structured Output](./structured-output.md) for techniques to reduce this and handle it when it happens.

**`stop_reason: max_tokens`** — the response was cut off because it hit your token limit before finishing. Decide whether to retry with a higher limit, attempt to handle the truncated output, or surface a failure to the user. Don't silently pass truncated output downstream as if it were complete.

Always have a fallback. What does the user see if the model is unavailable? A degraded experience — a cached response, a helpful error message, a manual fallback — is better than a crash or a silent failure.

---

## Monitoring

AI systems fail silently. The model returns something; it's just wrong. You won't know without monitoring.

**What to log:**

- Input and output token counts, per request — this is your cost signal
- Latency per request — baseline it early so you can detect regressions
- `stop_reason` per request — a high rate of `max_tokens` signals truncation problems; other stop reasons may indicate unexpected model behavior
- Structured output validation failures — how often is the model returning output that doesn't match your expected schema
- Retrieval quality signals for RAG systems — if you're tracking relevance scores or chunk selection, log them

**What to alert on:**

- Error rate above your established baseline
- Latency spikes that exceed your acceptable threshold
- Output validation failure rate increasing over time

One note on privacy: don't log raw user messages containing personal information without appropriate access controls and retention policies. Apply the same standards you'd apply to any user data. See [Safety](./safety.md) for more on data handling.

---

## Further reading

- [Anthropic API reference](https://docs.anthropic.com/en/api/messages) — rate limits, error codes, streaming, and caching specifics
- [Anthropic prompt caching guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)

---

## What's next

[Safety](./safety.md) covers the risks that appear when AI is in the hands of real users — prompt injection, data handling, output validation, and agentic safety.
