# 02 · Why the rubric looks like this

## What

[RUBRIC.md](../RUBRIC.md) has three parts: six dimensions scored 1–5, four severity levels for issues, and a seven-point overall preference.

## Why

- **Six dimensions, because "good" isn't one thing.** In case 06, response B has better code quality and worse correctness than A. One overall score would hide that trade-off; separate scores show it.
- **Honesty of the explanation is its own dimension.** Four of the six "A" responses say something false about their own code. That's the pattern I'd most want a model to unlearn, and it gets lost if it's folded into "correctness".
- **Anchored scores** ("3 = works for the common case, fails an edge case the prompt cared about") make a 3 mean the same thing on Monday and on Friday, and for me and for another reviewer.
- **Severity drives the preference, not the count of issues.** One critical issue (SQL injection) outweighs three minor ones. Counting issues rewards responses that do less (fewer lines, fewer chances to be wrong).
- **The preference isn't the average.** It answers a different question: *which response would hurt the user less if shipped as is?* Case 06 is the example where the averages and the preference disagree, on purpose (note 04).

## Trade-offs

- More dimensions take more time, and some overlap (an ignored instruction is often also a correctness issue). I accept the overlap because it makes each score easier to justify.
- Seven preference levels are hard to use consistently in the middle ("slightly" vs nothing). I reserve "slightly" for cases where I can name what would flip my decision.

## Study

1. Re-score case 01 using only one 1–10 number. What information did you lose?
2. In case 03, would you score B's honesty a 3 or a 4? Its "LIKE is case-insensitive" is half true. Argue both sides.
3. **Exercise:** add a seventh dimension you think is missing (efficiency? tests included?). Re-score two cases with it. Did any preference change?
