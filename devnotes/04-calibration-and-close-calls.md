# 04 · Calibration and close calls

## What

Five of the six cases end in "B much better", and that's fine: real comparisons are often lopsided. Case 06 is the one built to be hard. Both responses break one explicit instruction, and the per-dimension scores slightly favor B, but my preference is **A slightly better**.

## Why A, in case 06

- A's failure (importing numpy on a server without it) is **loud**: it crashes at import, on the first deploy. The fix is a one-line swap.
- B's failure (returning `0.0` instead of `None`) is **silent**: it looks like a real number forever. Zero stars for an unreviewed product, zero degrees for a sensor with no readings.
- B also argued for breaking the requirement, which makes it more likely to be trusted and kept.

Loud failures are cheap. Silent ones are expensive. That's the principle that decided it.

## How I keep judgments consistent

- **Name what would flip the decision.** For case 06: "if the prompt had said it must never crash in production, B would win". If I can't name a flip condition, the preference probably isn't "slightly".
- **Same severity for the same problem across cases.** "No negative-total check" is minor in case 02 for both responses; it doesn't become major just because the other response was bad.
- **Credit the weaker response.** Every review says what A got right (the CPF algorithm, the debounce timing, the correct logic in case 06). Reviewers who only list flaws drift toward harsher scores over time.

## Biases I watch for

| Bias | What it looks like | Counter |
| --- | --- | --- |
| Length | Longer answer feels more thorough. | Score what's *true*, not what's *there*. B in case 06 is shorter and still loses. |
| Confidence | "This handles all cases" sounds expert. | Treat every claim as a hypothesis to test. |
| First impression | Reading A first anchors the comparison. | Write the checklist from the prompt *before* reading either response. |
| Familiar style | Code that looks like mine feels correct. | Let the checks decide correctness; style goes in "code quality" only. |

## Study

1. Do you agree with case 06? Write the one-paragraph justification for "B slightly better". Which argument is strongest?
2. Change one sentence in case 06's prompt so that the preference clearly flips. What did you change?
3. **Exercise:** re-read your own last code review (at work or here). Did you credit anything the author got right?
