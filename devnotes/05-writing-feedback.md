# 05 · Writing feedback people can use

## What

Every review follows the same shape (verdict, how I checked, issues with evidence, credit, scores, preference, feedback for the model), but it's written in a **human voice**: first person, plain words, short paragraphs, and an honest "I went back and forth on this" when it's true.

## Why

Reviews on AI training platforms are read by people (QA reviewers, researchers) and used to teach models. Both need the same things:

- **The verdict first.** The reader knows where it's going, and can stop early if they agree.
- **Specific over general.** Compare:
  - ❌ "The code has some issues with edge cases."
  - ✅ "`split_bill(10000, 3)` returns `[3333, 3333, 3333]`, which is R$ 99,99."
- **Explain the consequence, not just the bug.** "Order is lost" is a fact. "The mailing list comes back shuffled, differently on each run" is why anyone should care.
- **Kind and direct at the same time.** No sarcasm, no hedging. Start with what works when something does, then say clearly what doesn't.
- **Feedback for the model must be actionable.** Not "be more careful", but "compare on `email.strip().lower()` and store the trimmed original".
- **The preference justification stands alone.** Platforms often show only that paragraph, so it repeats the key evidence instead of saying "see above".

## Small rules I follow

- One idea per paragraph; a table when there are three or more issues.
- Quote the response's own words when they're wrong ("ensures the total is preserved").
- Say "I" when it's my judgment and show the data when it's a fact.
- Admit uncertainty where it exists: "I'd score this a 3, maybe a 4". False certainty in a review is the same sin as in a response.
- In Portuguese (case 05), the same rules, in natural Brazilian Portuguese, not translated English.

## Study

1. Rewrite the case 04 preference paragraph in two sentences without losing the evidence.
2. Find a sentence in any review that could be more specific. Rewrite it.
3. **Exercise:** translate the case 02 review into Portuguese. Where did a literal translation sound wrong?
