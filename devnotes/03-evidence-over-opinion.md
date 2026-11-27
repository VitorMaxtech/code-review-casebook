# 03 · Evidence over opinion

## What

Every case has a `check.py` or `check.mjs` that runs both responses through named checks. `run_checks.py` extracts the first code block from each response, runs the checks in a separate process, and prints a table. A test (`tests/test_reviews_match_checks.py`) fails if any review quotes numbers that the checks don't produce.

```
case                             A       B
------------------------------------------
01-dedupe-emails               1/6     6/6
02-split-bill                  2/7     6/7
03-product-search              3/7     5/7
04-debounce                    4/7     7/7
05-validar-cpf                 3/6     6/6
06-average-close-call          0/4     3/4
```

## Why

- **"This seems wrong" is an opinion; `split_bill(10000, 3)` → `9999` is a fact.** Reviews with reproducible evidence are faster to verify, harder to dispute, and more useful to whoever trains on them.
- **The checks catch what reading misses.** I expected response B in case 03 to pass the accent test, because its prose sounded right. It didn't, and that became the most interesting finding in the case.
- **Faithful environment.** Case 06 runs without numpy because the prompt said the server has only the standard library. Testing in a richer environment would have made A look correct.
- **Each check runs in its own process,** so a response that crashes, or fails to import, can't take the others down.

## Checking the checks

Checks are code, and code has bugs. Mine did. In case 03, my first "sorted by name" check expected the wrong list twice:

1. I forgot that `LIKE '%de%'` is case-insensitive, so "**De**sconto" matches "de".
2. Then I forgot that "Su**co**" contains "co".

Both times, **both** responses "failed" the same check, and that was the clue: when every response fails the same check in the same way, suspect the check first. I fixed the expected values, and only then trusted the table.

## Trade-offs

- Not everything is checkable. "Is this explanation clear?" or "is this choice reasonable?" (case 06) need judgment. The checks support the review; they don't replace it.
- A passing check proves very little; a failing check proves a lot. Six passes don't mean the code is correct, only that I didn't find the bug.

## Study

1. In case 01, why does the order check use **ten** addresses instead of three? (Hint: with three, a set returns them in the right order 1 time in 6.)
2. Write a check for case 04 that you think response B would fail. Did it?
3. **Exercise:** add a seventh case of your own: prompt, two responses, check script, review. Then add it to `EXPECTED` in the test.
