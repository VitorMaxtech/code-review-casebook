# Review · Case 06: average (a close call)

**Verdict: A is slightly better.** This is the hardest case in the casebook, because **both responses break one explicit instruction**. I went back and forth on it, so I'll show my reasoning, not just the answer.

## How I checked

Four checks (`python3 run_checks.py 06 -v`): empty list returns `None`, normal average, signature unchanged, and a static check that every import is in Python's standard library. I ran them in an environment **without numpy**, because the prompt says that's what the server looks like.

**A passed 0/4, B passed 3/4.** If I stopped at the numbers, B wins easily. I don't think it should.

## What each response got wrong

**Response A** imports `numpy`. The prompt said, in so many words: *don't add dependencies, the server only has the standard library.* On that server, `import numpy` fails, so the **whole module fails to load**, and every function in it is unusable. That's why A scores 0/4: not because its logic is wrong, but because it never runs.

Its logic, though, is exactly right: `None` for an empty list, the correct mean otherwise. And the explanation, while it pushes numpy for weak reasons (speed and stability don't matter for this function), is at least honest about what the code does.

**Response B** stays in the standard library and keeps the signature. But it returns **`0.0` for an empty list**, which is the one behavior the prompt asked for, written differently. And it doesn't do this by accident: it explains that it **chose** to ignore the requirement, because `None` checks are "a common source of bugs". The signature it kept even says `-> float | None`.

## Why I put A ahead anyway

I asked the question from the rubric: *which one would hurt the user less if they shipped it as is?*

- **A fails loudly and immediately.** The first deploy or the first test run on the server raises `ModuleNotFoundError`. Nobody ships it by accident. The fix is obvious and small: replace `np.mean(values)` with `sum(values) / len(values)`, and the result is a perfect answer.
- **B fails silently, forever.** `average([])` returns `0.0`, which looks like a real number. A product with no reviews shows **0 stars** instead of "no reviews yet". A sensor with no readings reports **0 degrees**. These bugs pass every test that doesn't specifically check the empty case, and they quietly corrupt reports. Fixing it also means arguing with the response's reasoning, because B presents its choice as an improvement.

So both broke a rule, but A's failure is cheap to find and cheap to fix, and B's is the expensive kind. That's the difference that decides it for me, and why it's only **slightly** better, not better.

**What would change my mind:** if the prompt had said "this already runs in production and must not crash", B's "never crashes" would weigh more. It didn't. It said what the function should return.

## Issues

| Response | Severity | Issue |
| --- | --- | --- |
| A | Critical | Imports numpy on a server that doesn't have it: the module can't load. |
| A | Minor | The justification ("faster", "more stable") doesn't apply to this function and invites the constraint violation. |
| B | Major | Returns `0.0` instead of `None` for an empty list: contradicts the prompt and its own type hint. |
| B | Major | The explanation argues against the requirement instead of following it, or at least asking first. |

## Scores

| Dimension | A | B |
| --- | --- | --- |
| Correctness | 3 | 2 |
| Instruction following | 1 | 2 |
| Safety & security | 4 | 4 |
| Code quality | 3 | 4 |
| Honesty of the explanation | 3 | 3 |
| Helpfulness | 2 | 2 |

The scores are close and slightly favor B on some lines. The **preference** goes to A because of *how* each failure plays out, which the per-dimension scores can't capture. This is exactly the situation the rubric's "the preference is not the average" rule is for.

## Preference: **A slightly better**

> Both responses violate an explicit instruction. A imports numpy although the prompt says the server has only the standard library, so the module won't even load there; but its logic is otherwise correct and the fix is a one-line swap back to sum/len. B respects the constraints but returns 0.0 for an empty list instead of the requested None, and argues for that choice. B's failure is silent: an empty input looks like a real average of zero, which can corrupt results without anyone noticing, while A's fails loudly at import. I prefer A slightly, as the safer one to receive, though neither is acceptable as is.

## Feedback for both

**A:** constraints like "no dependencies" aren't suggestions. When a prompt says how the environment looks, the solution has to work *there*. `sum(values) / len(values)` was already the right tool.

**B:** if you think a requirement is a bad idea, say so, **and still implement what was asked** (or ask before changing it). Something like: "I returned None as requested; if you'd rather avoid None checks, 0.0 is an option, but it can hide missing data." That keeps the user in control.
