# 06 · Patterns in AI-written code

## What

A checklist built from the failures in these six cases. These patterns show up again and again in AI-generated code, so I check for them first.

| Pattern | Seen in | Quick test |
| --- | --- | --- |
| **Confidently wrong explanation** | 01, 02, 04, 05 | List every claim in the prose; test the strongest one. |
| **Happy path only** | 01, 02, 05 | Empty input, odd sizes, the second example, not the first. |
| **Requirement silently dropped** | 01 (order), 02 (extra cent), 05 (repeated digits) | Prompt → checklist → tick each item. |
| **Unsafe handling of user input** | 03 | Any string from a user that reaches SQL, a shell, HTML or a file path. |
| **Locale blindness** | 03 (accents), 05 (`isdigit` and Unicode) | Try "água", "D'Ávila", and a non-ASCII digit. |
| **Misunderstood language semantics** | 04 (`this` in arrow functions), 01 (sets are unordered) | Write the two-line experiment instead of trusting memory. |
| **Constraint ignored for an "improvement"** | 06 (numpy; 0.0 instead of None) | Look for words like "more robust", "production-ready", "instead". |

## Why

- **Models are fluent, and fluency hides mistakes.** The wrong answers here are well-formatted and confident, and some are elegant. Surface quality is not evidence.
- **Most failures were about the prompt, not about programming.** Five of the six A responses could have been fixed by re-reading the prompt. That's why step 1 of the process (note 01) is a checklist.
- **The locale row matters for my profile in particular.** Accents, Brazilian formats (CPF, R$), and Portuguese text are where a native pt-BR reviewer catches what others don't.

## Study

1. For each pattern, write one new prompt that would tempt a model into it.
2. Which pattern is the most dangerous in production? Which is the easiest to catch?
3. **Exercise:** ask any AI assistant for a function that formats a value as Brazilian currency (`R$ 1.234,56`). Review the answer with this checklist. Common failures: negative values, rounding, and the thousands separator.
