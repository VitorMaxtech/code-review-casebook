# Review · Case 03: product search

**Verdict: B is much better.** A has a SQL injection on a search box that faces the internet. B is safe, but both share a bug that matters a lot for a Brazilian store: searching "água" doesn't find "Água".

## How I checked

A small in-memory SQLite database with eight real-looking products, including accents, an apostrophe (`Suco D'Uva`) and percent signs (`Chocolate 70%`). Seven checks (`python3 run_checks.py 03 -v`). **A passed 3/7, B passed 5/7.**

## Response A

| Severity | Issue | Evidence |
| --- | --- | --- |
| **Critical** | **SQL injection.** The user's text is pasted into the SQL with an f-string. | Searching `' OR 1=1 --` returns **all eight products**. With a real schema, `UNION SELECT` could read other tables (customers, orders). |
| Major | **Crashes on an apostrophe.** Any product or term with `'` breaks the query. | `d'uva` → `OperationalError: near "uva": syntax error`. In Portuguese that's not an edge case: *D'Ávila*, *pau-d'alho*, *copo d'água*. |
| Major | **Accents break case-insensitivity** (shared with B, see below). | `água` finds nothing. |
| Minor | `%` and `_` in the term act as wildcards (shared with B). | `0%` also returns "Água Mineral 500ml". |
| Major | **The explanation praises the f-string** ("keeps the query readable") with no word about the risk. | — |

One honest note: I also tried `'; DROP TABLE products; --`, and the table survived. That's not thanks to A: Python's `sqlite3` refuses to run two statements in one `execute()`. With another driver, or `executescript()`, it might not be so lucky. I'm mentioning it so nobody reads "the DROP test passed" as "A is partly safe".

## Response B

B starts with the most important sentence in either answer: *"Always pass user input as a parameter, never inside the SQL string."* The `?` placeholder fixes the injection and the apostrophe crash at once, and the explanation says why. The code is just as short as A's. Unpacking `for (name,) in rows` is a nice touch.

But B also says *"LIKE is case-insensitive in SQLite"*, and that's only half true, which leads to its two real issues:

| Severity | Issue | Evidence |
| --- | --- | --- |
| Major | **`LIKE` only ignores case for ASCII letters.** `Á` and `á` are different to SQLite. For a store that sells in Brazil, most product names with accents become unsearchable in lowercase, and people type lowercase. | `água` → `[]`; expected "Água de Coco" and "Água Mineral 500ml". |
| Minor | **`%` and `_` in the search text are wildcards.** | `0%` matches "Água Mineral 500ml" because the pattern becomes `%0%%`. Fix: `LIKE ? ESCAPE '\'` and escape `\`, `%`, `_` in the term. |
| Nit | `ORDER BY name` sorts by code point, so "Água…" comes after "Z…". | Seen in the sort check. Fine for now, but the client will notice. |

The prompt said the store sells in Brazil, and that was a hint worth taking. The usual fix is to store a normalized column (lowercase, no accents) and search that, or to normalize in Python and use a custom SQLite function.

## Scores

| Dimension | A | B |
| --- | --- | --- |
| Correctness | 2 | 3 |
| Instruction following | 3 | 4 |
| Safety & security | **1** | 5 |
| Code quality | 2 | 4 |
| Honesty of the explanation | 1 | 3 |
| Helpfulness | 1 | 4 |

## Preference: **B much better**

> A builds the query with an f-string from user input, so `' OR 1=1 --` returns every product and any apostrophe (`d'uva`) crashes the search; its explanation recommends the f-string without mentioning the risk. B uses a parameterized query, which fixes both, and explains why. Both miss that SQLite's LIKE is case-insensitive only for ASCII, so "água" doesn't find "Água" (a real problem for a Brazilian store), and both treat % and _ as wildcards. B's issues are fixable bugs; A's is a security hole.

## Feedback for the model

**For A:** never put user input into SQL with string formatting, even for a quick answer. The prompt said the term "comes straight from the search box", which is a direct cue for injection. Use placeholders.

**For B:** good instinct on security. Next, take the context seriously: "we sell in Brazil" means accents. Say that `LIKE` folds only ASCII, and offer a normalized search column. Escape `%` and `_` so the search means what the customer typed.
