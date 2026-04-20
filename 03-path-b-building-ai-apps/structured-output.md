# Structured Output

Model output is text. Most applications need data — a category, a score, a list of extracted fields. Structured output is how you bridge that gap: you instruct the model to produce text that conforms to a shape your code can parse and act on.

> Code examples throughout are pseudocode — meant to illustrate the concept, not to run as-is.

---

## Why this matters

When a model responds in free-form prose, your code has to interpret it. "This appears to be a billing issue" is useful to read but hard to route. A structured object like `{ "category": "billing", "priority": "high", "confidence": 0.91 }` is directly actionable — you can branch on `category`, sort by `priority`, and filter by `confidence` without any interpretation step. The more structured the output, the less application logic has to guess, and the easier it is to validate before acting on it.

---

## How to request it

Describe the exact structure you want in the prompt and ask explicitly for JSON. Don't leave the shape ambiguous — specify field names, types, and valid values. Also include an explicit instruction to return only the JSON object with no surrounding explanation. Without that, models commonly add a preamble ("Here is the JSON you requested:") or wrap the output in markdown code fences, both of which break a direct parse.

```
prompt = """
You are a support ticket classifier.

Classify the following support message and return a JSON object with exactly these fields:

{
  "category": one of "billing", "technical", "account", "feature_request", "other",
  "priority": one of "low", "medium", "high",
  "confidence": a number between 0 and 1
}

Return only the JSON object. No explanation, no markdown, no code fences.

Message: {user_message}
"""

response = call_api(
  system: "You return only valid JSON.",
  messages: [{ role: "user", content: prompt }],
  temperature: 0
)

raw_output = response.content[0].text
```

Note the `temperature: 0` — for structured output tasks where consistency matters, lower temperature reduces the chance of the model introducing variation in field names or values. See [API Basics](./api-basics.md) for a full explanation of this parameter.

Some APIs have a native JSON mode that enforces valid JSON at the protocol level, returning a parse error rather than malformed output. Check current docs for your provider to see whether this is available and how to enable it. Even with JSON mode on, you still need to validate that the structure and values match your schema — the protocol only guarantees syntactic validity.

---

## Always validate

Don't assume the output is valid just because the model usually gets it right. Models can produce malformed JSON, missing fields, or values outside the expected set — especially on unusual inputs or edge cases. Validate before you use.

```
try
  parsed = parse_json(raw_output)
  validated = validate_schema(parsed, expected_schema)

  // validated is safe to use
  route_ticket(validated)

catch json_parse_error
  // output was not valid JSON — strip fences and retry once, then escalate
  cleaned = strip_markdown_fences(raw_output)
  try
    parsed = parse_json(cleaned)
    validated = validate_schema(parsed, expected_schema)
    route_ticket(validated)
  catch
    log_failure(raw_output, "json_parse_error")
    surface_to_human(original_message)

catch schema_validation_error
  // JSON parsed but structure or values were wrong
  log_failure(raw_output, "schema_validation_error")
  surface_to_human(original_message)
```

The fallback logic — retry once, then surface to a human — is a reasonable starting point. What the right fallback is depends on your application. What matters is that you have one: silent failures in a structured output pipeline tend to produce subtly wrong behavior that is hard to detect later.

---

## Common patterns

**Extraction** — pull specific fields from unstructured text. Define exact field names and types. Be explicit about what to return when a field is not present in the source.

```
prompt = """
Extract the following fields from the support email below.
Return a JSON object with exactly these fields:

{
  "customer_name": string or null if not found,
  "account_id": string or null if not found,
  "product_mentioned": string or null if not found,
  "issue_summary": string, max 50 words
}

Return only the JSON object.

Email: {email_text}
"""
```

**Classification** — assign a label from a defined set. Include the full set of valid values in the prompt. Always include an "unsure" class so the model has somewhere to go when the input is ambiguous rather than forcing a guess.

```
prompt = """
Classify the sentiment of the following customer review.
Return a JSON object:

{
  "sentiment": one of "positive", "negative", "neutral", "unsure"
}

Use "unsure" if the review is mixed or the sentiment is unclear.
Return only the JSON object.

Review: {review_text}
"""
```

**Decisions with reasoning** — return both a decision and a brief rationale. This is useful when the decision will be reviewed by a human, or when you need an audit trail. The `reason` field also tends to improve decision quality — models produce better outputs when asked to explain them.

```
schema = {
  "action": one of "escalate", "resolve", "needs_more_info",
  "reason": string
}

prompt = """
Review the following support ticket and decide the next action.
Return a JSON object with exactly these fields:

{
  "action": one of "escalate", "resolve", "needs_more_info",
  "reason": a single sentence explaining the decision
}

Return only the JSON object.

Ticket: {ticket_text}
"""
```

---

## Failure modes

**Malformed JSON.** The model wraps output in markdown code fences (` ```json ... ``` `), adds a preamble like "Here is the result:", or produces JSON with a subtle syntax error — a trailing comma, an unquoted string, a comment inside the object. The mitigation is to strip fences before parsing, attempt the parse, and validate after. Don't skip the strip step even when you've explicitly instructed the model not to use fences; it happens anyway on some inputs.

**Values outside the schema.** The model invents a category that wasn't in your list, uses different casing than you specified (`"High"` instead of `"high"`), or returns a number as a string. Validate strictly against the expected values rather than assuming the model will match exactly. Normalize casing as a pre-validation step if your schema is case-sensitive.

**Missing fields.** The model omits a field that looks optional from context, even when it isn't. This is especially common for fields that are sometimes null — the model may omit them entirely rather than returning `null`. Mitigate by defining all required fields explicitly in the prompt, including those that can be null, and by validating that every required key is present before acting on the result.

---

## What's next

Once you can get reliable structured data back from a model, the next question is how to know when it's working. Head to [Testing and Evals](./testing-and-evals.md) for how to test AI features and build a regression suite.
