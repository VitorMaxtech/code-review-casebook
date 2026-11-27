# 🔍 code-review-casebook

**Six side-by-side reviews of AI-written code**, done the way AI training platforms ask for them: a prompt, two model responses (A and B), a rubric, scores, an overall preference and a written justification. Every claim in every review is backed by a check you can run.

This is the AI trainer job itself, shown instead of described.

## The cases

| # | Task | Language | What it tests | Verdict |
| --- | --- | --- | --- | --- |
| [01](cases/01-dedupe-emails/review.md) | Dedupe a sign-up list | Python | Dropped requirements, sets are unordered | B much better |
| [02](cases/02-split-bill/review.md) | Split a restaurant bill | Python | Money and rounding, confidently wrong claims | B much better |
| [03](cases/03-product-search/review.md) | Search products in SQLite | Python | **SQL injection**, accents in a Brazilian store | B much better |
| [04](cases/04-debounce/review.md) | `debounce` with `this` and args | JavaScript | Language semantics (`this` in arrow functions) | B much better |
| [05](cases/05-validar-cpf/review.md) | Validar CPF *(em português)* | Python | Explicit rules ignored, Unicode digits | B muito melhor |
| [06](cases/06-average-close-call/review.md) | Fix `average([])` | Python | **A close call:** both break one instruction | A slightly better |

Start with **case 06** for the reasoning, **case 03** for security, and **case 05** for a review written in Portuguese.

## How each review is built

1. The prompt becomes a checklist of requirements ([note 01](devnotes/01-how-i-review.md)).
2. Both responses run through checks for every requirement and the edge cases the context suggests ([note 03](devnotes/03-evidence-over-opinion.md)).
3. Every claim in the responses' explanations is marked true or false.
4. Scores on six dimensions from the [rubric](RUBRIC.md), then a separate overall preference ([note 02](devnotes/02-the-rubric.md), [note 04](devnotes/04-calibration-and-close-calls.md)).
5. A write-up in plain, human language, with feedback the model could act on ([note 05](devnotes/05-writing-feedback.md)).

## Run the evidence

Python 3.10+ and Node 22+, no packages to install.

```bash
python3 run_checks.py          # pass counts for A and B in every case
python3 run_checks.py 03 -v    # one case, with the detail of each failure
python3 -m unittest -v         # checks that each review quotes the real numbers
```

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

Case 06 is the reason the pass counts aren't the verdict: B passes more checks, and I still prefer A. [The review](cases/06-average-close-call/review.md) explains why.

## Structure

```
RUBRIC.md                 dimensions, severity levels, preference scale
cases/NN-name/
  prompt.md               what the user asked
  response_a.md           model response A (prose + code, as received)
  response_b.md           model response B
  check.py | check.mjs    the evidence: named checks run against both
  review.md               the review
run_checks.py             extracts the code from each response and runs the checks
casebook/checklib.py      helpers for the Python checks
tests/                    keeps review numbers in sync with the checks
devnotes/                 the method, with study exercises
```

The prompts and responses were written for this casebook to illustrate common failure patterns ([note 06](devnotes/06-ai-code-failure-patterns.md)). They are not copied from any platform.
