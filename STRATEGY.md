# Strategy

Sum of squares of the even integers on one line (up to 500,000 integers,
each up to 1,000 digits, 5 MB line, 5 s cap on large tests).

- Read the single input file as bytes and `split()` it — no decode pass.
- Parity comes from the last byte of each token (`0 2 4 6 8`), so odd
  tokens, including 1,000-digit ones, never pay for `int()` conversion.
  This covers the all-odd and few-even hidden shapes.
- Even tokens convert with exact `int()` and square exactly; negatives
  square positive, 0 adds 0, no evens answers 0.
- Only tokens longer than 30 bytes go through a square cache: repeated
  huge values are reused, while small tokens skip the dict lookup that
  benchmarking showed costs more than squaring them.

Verified against the 4 public examples, 60 randomized fuzz cases
(including 1,000-digit and negative values) against a naive reference,
and worst-shape benchmarks: 500k small integers, 250k odds with 1k huge
odds, 4k huge integers, 200k mixed sizes, 200k repeats — all correct
and each well under the 5 s cap on this machine.
