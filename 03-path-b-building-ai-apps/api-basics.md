# API Basics

[Chatbots 101](./chatbots-101.md) explains the concepts. This doc shows the shape of an actual API request and response so you can go from reading to building.

> Code examples throughout are pseudocode — meant to illustrate the concept, not to run as-is.

---

## The messages structure

Every call to the API sends a list of messages. Each message has a role and content.

```
request = {
  system: "You are a helpful assistant.",
  messages: [
    { role: "user", content: "What is the capital of France?" }
  ],
  max_tokens: 1024  // covered in "What to set" below
}
```

There are three roles:

**system** — Instructions that govern the model's behavior for the entire conversation. Not a message in the list; it's a top-level field. This is where you define the persona, set constraints, and provide standing context.

**user** — A message from the human. This is what your user sent, or a structured prompt you've constructed on their behalf.

**assistant** — A message from the model. When you include previous assistant responses in the messages list, you're giving the model its own prior output as context.

---

## Conversation history

The model has no memory between API calls. Each call is stateless — the model knows only what you send in that request. Maintaining a conversation is your job: you accumulate messages and send the full history on every turn.

```
system_prompt = "You are a helpful assistant."
history = []

// Turn 1
history.append({ role: "user", content: "What's the return policy?" })
response = call_api(system: system_prompt, messages: history)
history.append({ role: "assistant", content: response.content[0].text })  // text block accessor

// Turn 2
history.append({ role: "user", content: "What if I don't have the original packaging?" })
response = call_api(system: system_prompt, messages: history)
history.append({ role: "assistant", content: response.content[0].text })
```

Every turn: append the user message, call the API with the full history, append the response, repeat.

History grows with every turn. Eventually it will approach the model's context window limit. Plan for this early — common strategies are truncating older messages, summarizing past turns, or using a sliding window. What you choose affects both cost and coherence.

---

## The response object

The API returns more than just the text. A typical response looks like this:

```
response = {
  content: [
    { type: "text", text: "We accept returns within 30 days..." }
  ],
  usage: {
    input_tokens: 42,
    output_tokens: 87
  },
  stop_reason: "end_turn"
}
```

**content** — A list of content blocks. For text responses there will usually be one block with `type: "text"`. If the model uses tools, additional block types appear here.

**usage** — Token counts for the request. `input_tokens` is everything you sent (system prompt, history, user message). `output_tokens` is what the model generated. This is what drives cost, so logging it is useful from day one.

**stop_reason** — Why the model stopped generating. Two values matter most:

- `"end_turn"` — the model finished naturally. This is the normal case.
- `"max_tokens"` — the model hit the token limit you set before it was done. The response is truncated. If you see this regularly, either raise `max_tokens` or investigate whether your prompts are producing unexpectedly long outputs.

Check the current API docs for the full list of stop reason values — there are a few others relevant to tool use.

---

## What to set

Most API parameters have defaults and can be ignored at first. Two are worth understanding before you ship anything.

**`max_tokens`** — The maximum number of tokens the model will generate in a single response. You must set this explicitly; there is no open-ended default. Set it high enough that normal responses won't be cut off, but not arbitrarily high — you pay for output tokens. If you're unsure, start with a conservative estimate and adjust based on what you observe. Check current API docs for the allowed range.

**`temperature`** — Controls how deterministic the model's output is. At `0`, the model is as predictable as possible: given the same input, it will produce the same (or very similar) output each time. Higher values introduce more variation. Use `0` or near `0` for tasks where consistency matters — data extraction, classification, structured output. Use higher values when variety is useful — brainstorming, creative writing, generating multiple alternatives. Check current API docs for the valid range.

---

## Further reading

- [Anthropic Messages API reference](https://docs.anthropic.com/en/api/messages) — full parameter list, content block types, stop reasons
- [Anthropic SDK quickstarts](https://docs.anthropic.com/en/docs/quickstart) — working examples in multiple languages

---

## What's next

When you're ready to get structured data out of the model reliably, head to [Structured Output](./structured-output.md).
