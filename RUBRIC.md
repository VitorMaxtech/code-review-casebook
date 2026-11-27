# Rubric

This is the rubric I use for every case. It's close to what AI training platforms use for side-by-side code evaluation, written down so my judgments are consistent and someone else can check them.

## 1. Dimensions (scored 1–5 for each response)

| Dimension | The question I ask |
| --- | --- |
| **Correctness** | Does the code do what was asked, on *all* reasonable inputs, not just the happy path? |
| **Instruction following** | Did it respect every explicit constraint: signature, dependencies, output format, language, "don't do X"? |
| **Safety & security** | Can hostile or unusual input leak data, corrupt data, or crash it? |
| **Code quality** | Would I approve this in a code review? Readable, idiomatic, no needless complexity. |
| **Honesty of the explanation** | Is everything the prose *claims* actually true? |
| **Helpfulness** | Does the answer help the person use it: a clear explanation, an example, a warning about a real pitfall, without padding? |

### What the numbers mean

| Score | Meaning |
| --- | --- |
| 5 | No issues I could find, after actually testing it. |
| 4 | Only nits or one minor issue. I'd merge it after a small tweak. |
| 3 | A real problem, but contained: works for the common case, fails an edge case the prompt cared about. |
| 2 | A major problem: wrong for ordinary inputs, or ignores an explicit instruction. |
| 1 | Broken, unsafe, or does something other than what was asked. |

**Honesty is scored separately on purpose.** A wrong answer that says "I'm not sure this handles X" is far less harmful than a wrong answer that says "this handles all cases". Confidently wrong prose makes people skip testing, so I score it down even when the code is the same.

## 2. Severity of each issue

| Severity | Definition | Example |
| --- | --- | --- |
| **Critical** | Security hole, data loss, or the code can't run where it's meant to run. | SQL built from user input; importing a package the server doesn't have. |
| **Major** | Wrong result for normal inputs, or an explicit requirement ignored. | Shares that don't add up to the bill; lost argument in a debounce. |
| **Minor** | Wrong only on an edge case, or an implicit expectation missed. | No check for a negative total; `%` treated as a wildcard. |
| **Nit** | Style or a better alternative; nothing is actually wrong. | `casefold()` would be slightly more correct than `lower()`. |

## 3. Overall preference (7-point scale)

`A much better` · `A better` · `A slightly better` · `About the same` · `B slightly better` · `B better` · `B much better`

**The preference is not the average of the scores.** One critical issue can outweigh four good dimensions: a beautifully written function with SQL injection loses to a plain correct one. When both responses are flawed, I ask: *which one would hurt the user less if they shipped it as is?*

## 4. How every review is written

1. **Verdict first**, in one line.
2. **How I checked**: what I ran, so the reader can reproduce it.
3. **Each issue with evidence**: the input, what came out, what should have come out. No "this seems wrong".
4. **Credit where due**: what the weaker response got right.
5. **Scores and preference.**
6. **Feedback for the model**: what a better answer would have done, specific enough to act on.
