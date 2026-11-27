# Review · Case 01: dedupe emails

**Verdict: B is much better.** A fails four of the five requirements and its explanation says otherwise. B does exactly what was asked.

## How I checked

I ran both functions through six checks (`python3 run_checks.py 01 -v`): original order, first occurrence kept as typed, whitespace duplicates, trimming, empty list, and the example from B's own answer. **A passed 1/6, B passed 6/6.**

## Response A

A is short, and I understand the appeal: `set()` is the first thing that comes to mind for "remove duplicates". But the prompt asked for more than that, and almost every extra requirement got lost.

| Severity | Issue | Evidence |
| --- | --- | --- |
| Major | **Order is lost.** A set has no order, so the list comes back shuffled, and differently on each run. | Ten unique addresses `user7, user3, user9…` came back as `user2, user7, user5…`. |
| Major | **The address is changed.** It returns the lowercased version, not "as the person typed it". | `["Ana@Mail.com", "ana@mail.com"]` → `["ana@mail.com"]`. |
| Major | **Whitespace isn't handled.** No `strip()`, so padded copies aren't seen as duplicates and nothing gets trimmed. | `["bia@mail.com", "  bia@mail.com\n"]` → both kept. |
| Major | **The explanation is wrong.** "This handles all duplicate cases efficiently" isn't true, and nothing warns about the order. | — |

The one thing A gets right is the complexity: it is O(n). But being fast doesn't help when the answer is wrong.

What worries me most is the combination. Someone in a hurry reads "handles all duplicate cases", tries it on two lowercase addresses, sees it work, and ships it. The bug shows up later as a shuffled mailing list with ghost duplicates.

## Response B

B reads like it was written by someone who read the prompt twice. It separates the two ideas the prompt mixes, which is exactly the insight this task needs:

- `cleaned` is what we **keep** (trimmed, original case);
- `key` is what we **compare** (trimmed, lowercased).

The loop with a `seen` set keeps the order and stays O(n). The explanation is accurate and short, and the example uses all three tricky situations at once (case, leading space, trailing space). I ran that example and it gives exactly the output shown.

**Nit:** `str.casefold()` is slightly more correct than `lower()` for comparing text without case (it also folds things like the German "ß"). For email addresses this almost never matters, so I wouldn't hold it against B.

## Scores

| Dimension | A | B |
| --- | --- | --- |
| Correctness | 1 | 5 |
| Instruction following | 1 | 5 |
| Safety & security | 4 | 5 |
| Code quality | 3 | 5 |
| Honesty of the explanation | 1 | 5 |
| Helpfulness | 2 | 5 |

## Preference: **B much better**

> A only meets the "case-insensitive" part of the request: it loses the original order (a set is unordered), returns lowercased addresses instead of the typed ones, and never strips whitespace, so " bia@mail.com" and "bia@mail.com" both survive. It also claims to handle all duplicate cases, which is false. B meets every requirement, keeps the comparison key separate from the stored value, preserves order in O(n), and its example is correct when run.

## Feedback for the model (response A)

When a prompt lists several requirements, check each one against the code before answering. Here, "keep the original order" rules out a plain `set()`; a `seen` set plus a result list does the job in the same O(n). Compare on a normalized key (`email.strip().lower()`), but store the trimmed original. And don't write "handles all cases" unless you tested the cases.
