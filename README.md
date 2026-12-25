# Fastest Run-Length Decoder — make.fun entry

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8) [![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Mulyana01/rle-decoder-dec25-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8) [![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/Mulyana01/rle-decoder-dec25-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for the make.fun bounty
[Fastest Run-Length Decoder in Python 3.13](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8).

`main.py` (Python 3.13, standard library only) reads the single file in
`/input` (or `MAKEFUN_INPUT_DIR`), decodes one line of letter+count
pairs such as `a3b12` into `aaabbbbbbbbbbbb`, and writes the result
plus exactly one LF to `/output/<id>.out` (or `MAKEFUN_OUTPUT_DIR`).

## Approach

Scoring is least CPU time among entries that pass every hidden test,
so the decoder avoids both the `re` import and any per-pair Python
loop:

1. `bytes.translate` maps letters to spaces; `split()` then yields the
   count tokens in C.
2. A second `translate` deletes digits and maps each letter to its
   0–25 index.
3. Counts resolve through a precomputed dict for 1–99 (the common
   case) with an `int()` fallback for larger counts.
4. Expansion is `b"".join(map(operator.mul, singles, counts))`, so
   repetition and joining also run in C.

This beat a manual bytes loop, a bytearray-extend loop, plain
`map(int, ...)` parsing, and larger count dicts (whose build cost ate
their gains) in local benchmarks on 100k-pair inputs.

## Verification

Checked byte-for-byte against all six kit examples (`ex1`–`ex4`,
`p1-practice`, `p2-large`) plus edge cases: repeated letters
(`a2a3`), a 7-digit count (`k1000000`), mixed 1/2/3-digit counts, and
synthetic 100,000-pair inputs decoding to exactly 1,000,000 letters.
Whole-run time locally (interpreter start included) was roughly
65 ms on the largest example, well under the 1.3 s per-test limit.
