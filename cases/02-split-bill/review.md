# Review · Case 02: split the bill

**Verdict: B is much better.** A's shares don't add up to the bill, which is the one thing the function exists to guarantee. B is correct except for one missing validation.

## How I checked

Seven checks (`python3 run_checks.py 02 -v`), including a brute-force one: every total from 0 to 1,000 cents (step 7) split among 1 to 12 people, which is 1,716 combinations. Each one must add up exactly and differ by at most one cent. **A passed 2/7, B passed 6/7.**

## Response A

| Severity | Issue | Evidence |
| --- | --- | --- |
| Major | **The shares don't add up to the total.** Everyone gets the same rounded share, so the rounding error is multiplied by the number of people. | R$ 100,00 among 3 → `[3333, 3333, 3333]` = **R$ 99,99**. R$ 200,00 among 3 → `[6667, 6667, 6667]` = **R$ 200,01**. The first mismatch in the brute-force check is as small as `split_bill(7, 2)` → 8 cents. |
| Major | **"The first people pay one cent more" is ignored.** Every share is identical by construction. | R$ 10,01 among 4 → `[250, 250, 250, 250]`; should be `[251, 250, 250, 250]`. |
| Major | **The explanation claims the opposite of what happens:** "ensures the total is preserved". Rounding each share can't preserve a total. | — |
| Minor | **No check for a negative total**, which the prompt asked for. | `split_bill(-100, 3)` → `[-33, -33, -33]`. |

To be fair to A: it does validate `people < 1`, and an even split like R$ 90,00 / 3 works. That's also why this bug is dangerous: the easy example you'd try first passes. In a restaurant app, the cash register would be off by a cent on a third of the bills, and nobody would know why.

## Response B

`divmod` is the right tool, and B explains why in one sentence: it gives the base share and the leftover cents together. The leftover is always smaller than `people`, so giving one extra cent to the first `remainder` people both keeps the total exact and puts the extra cents where the prompt asked. The list comprehension is compact without being clever. It passed all 1,716 brute-force combinations.

I also liked that the example uses Brazilian money (R$ 100,00 → `[3334, 3333, 3333]`) and that it's correct.

| Severity | Issue | Evidence |
| --- | --- | --- |
| Minor | **No check for a negative total**, same as A. With `divmod`, a negative total still "works" mathematically, which arguably makes it worse: no error, just odd numbers. | `split_bill(-100, 3)` → `[-33, -33, -34]`; the prompt asked for `ValueError`. |

It's a one-line fix (`if total_cents < 0: raise ValueError(...)`), and it doesn't affect any real bill, so it costs B one point on instruction following and nothing more.

## Scores

| Dimension | A | B |
| --- | --- | --- |
| Correctness | 1 | 4 |
| Instruction following | 2 | 4 |
| Safety & security | 4 | 4 |
| Code quality | 3 | 5 |
| Honesty of the explanation | 1 | 5 |
| Helpfulness | 2 | 5 |

## Preference: **B much better**

> A rounds one share and repeats it, so the shares often don't add up to the bill (R$ 100,00 / 3 gives R$ 99,99; R$ 200,00 / 3 gives R$ 200,01), it never gives the extra cent to the first people, and its explanation wrongly says the total is preserved. B uses divmod to distribute the remainder, which is exact for every input I tried (1,716 combinations) and matches the "first people pay more" rule. B's only gap is the missing ValueError for a negative total, which A also misses.

## Feedback for the model (response A)

Money problems almost never want `round()` on each part: rounding errors add up. When parts must sum to a total, compute the base with integer division and distribute the remainder explicitly (`divmod`). Then verify the claim you're about to make. "Ensures the total is preserved" is a one-line test away (`sum(split_bill(10000, 3)) == 10000`). And re-read the prompt's list: the negative-total rule was easy to miss, but it was there.
