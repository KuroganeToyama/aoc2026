import re
from pathlib import Path


def solve(text: str) -> str:
    seed = re.search(r"Seed:\s*(\S+)", text).group(1)
    start = int(re.search(r"Password start:\s*(\d+)", text).group(1))
    length = int(re.search(r"Password length:\s*(\d+)", text).group(1))

    s = list(seed)
    end = start - 1 + length  # 1-indexed start -> 0-indexed slice end
    n = 1
    while len(s) < end:
        s.extend(reversed(s[n - 1 : 2 * n - 1]))
        n += 1
    return "".join(s[start - 1 : end])


if __name__ == "__main__":
    example = "Seed: abcde\nPassword start: 60\nPassword length: 8\n"
    assert solve(example) == "dceacbed", solve(example)
    print(solve((Path(__file__).parent / "input.txt").read_text()))
