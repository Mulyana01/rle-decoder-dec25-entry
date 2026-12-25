"""Fastest run-length decoder (make.fun bounty, Python 3.13, stdlib only).

Reads the single input file in MAKEFUN_INPUT_DIR (default /input),
decodes letter+count pairs (e.g. b"a3b12" -> b"aaabbbbbbbbbbbb"), and
writes the result plus one LF to MAKEFUN_OUTPUT_DIR (default /output)
under the same id with a .out suffix.

Method, chosen by local benchmark against a manual bytes loop and
several translate/split variants (no `re` import): two C-speed
bytes.translate passes split the line into letters and count tokens,
counts resolve through a small dict (1..99) with an int() fallback,
and expansion is b"".join(map(operator.mul, ...)) so every per-pair
step runs in C rather than in a Python loop.
"""

from operator import mul
from os import environ, listdir, makedirs

# letter -> 0..25 index into _SINGLES; digits and the trailing LF are
# deleted in the same translate pass.
_TO_INDEX = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", bytes(range(26)))
# letter or LF -> space, so split() yields exactly the count tokens.
_TO_SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\n", b" " * 27)
_SINGLES = tuple(bytes([c]) for c in range(97, 123))
# Most counts are small; a dict hit beats int() parsing per token.
_COUNTS = {str(i).encode(): i for i in range(1, 100)}


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as f:
        data = f.read()
    tokens = data.translate(_TO_SPACE).split()
    try:
        counts = list(map(_COUNTS.__getitem__, tokens))
    except KeyError:
        counts = [_COUNTS.get(t) or int(t) for t in tokens]
    letters = map(_SINGLES.__getitem__, data.translate(_TO_INDEX, b"0123456789\n"))
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    decoded = b"".join(map(mul, letters, counts))
    try:
        f = open(out_dir + "/" + out_name, "wb")
    except FileNotFoundError:
        # The grader normally provides the output directory; create it
        # rather than fail the test if it does not exist yet. The try
        # costs nothing on the normal path.
        makedirs(out_dir, exist_ok=True)
        f = open(out_dir + "/" + out_name, "wb")
    with f:
        f.write(decoded)
        f.write(b"\n")


if __name__ == "__main__":
    main()
