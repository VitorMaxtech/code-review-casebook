# 01 · How I review a pair of responses

## What

The same seven steps for every case:

1. **Read the prompt and turn it into a checklist.** Case 02's prompt becomes: shares are ints · sum equals total · first people pay the extra cent · ValueError for people < 1 · ValueError for negative total. Five items, five things to verify.
2. **Notice the context clues.** "Comes straight from the search box" means injection risk. "We sell in Brazil" means accents. "Locked-down server" means the dependency rule is real.
3. **Predict before running.** I write down what I expect each response to get wrong. Being wrong about a prediction is the most useful moment in a review: it means I misunderstood something.
4. **Run it.** Write checks for every checklist item plus the edge cases the context suggests (note 03).
5. **Read the prose as carefully as the code.** List every claim ("handles all cases", "arrow functions keep `this`", "ensures the total is preserved") and mark each one true or false.
6. **Score, then decide the preference separately** (note 02).
7. **Write it up** for a reader who didn't see the responses (note 05).

## Why

- **The checklist prevents the most common reviewer mistake:** judging the code that's *there* and forgetting what's *missing*. Response A in case 05 has a lovely CPF algorithm, and it still ignores half of the prompt.
- **Predicting first** keeps me honest. Without it, every result feels like "what I expected".
- **Prose claims are part of the answer.** A user reads the explanation first, and often trusts it instead of testing.

## Trade-offs

- This takes longer than reading and giving a gut score. On a paid platform there's a time budget per task, so with practice steps 1, 3 and 5 become mental, and step 4 shrinks to the two or three checks that matter most.

## Study

1. Take case 03's prompt and write the checklist before reading the responses. Did you catch "we sell in Brazil"?
2. Pick any response and list every claim in its prose. Which ones could you verify in under a minute?
3. **Exercise:** find a real AI answer to a coding question (from any assistant) and review it with these seven steps.
