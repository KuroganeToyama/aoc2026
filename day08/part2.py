import re
from math import isqrt
from pathlib import Path

OFFSET = 100000000000000


def char_at(seed: str, p: int) -> str:
    """Letter at 0-indexed position p of the infinitely extended string.

    After step n the length is L0 + n(n+1)/2. Step n appends, reversed, the n
    letters at 0-indexed positions n-1 .. 2n-2. So position p written by step n
    at offset k (0 <= k < n) equals the letter at position 2n-2-k, which is
    always earlier, so we can trace back until we land in the seed.
    """
    l0 = len(seed)
    while p >= l0:
        q = p - l0
        # largest n with (n-1)n/2 <= q  -> step n wrote position p
        n = (1 + isqrt(1 + 8 * q)) // 2
        while (n - 1) * n // 2 > q:
            n -= 1
        while n * (n + 1) // 2 <= q:
            n += 1
        k = q - (n - 1) * n // 2
        p = 2 * n - 2 - k
    return seed[p]


def solve(text: str, offset: int = OFFSET) -> str:
    seed = re.search(r"Seed:\s*(\S+)", text).group(1)
    start = int(re.search(r"Password start:\s*(\d+)", text).group(1)) + offset
    length = int(re.search(r"Password length:\s*(\d+)", text).group(1))
    return "".join(char_at(seed, start - 1 + i) for i in range(length))


if __name__ == "__main__":
    example = "Seed: abcde\nPassword start: 60\nPassword length: 8\n"
    assert solve(example, 0) == "dceacbed", solve(example, 0)
    assert solve(example) == "edebcaac", solve(example)
    print(solve((Path(__file__).parent / "input.txt").read_text()))
