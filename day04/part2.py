def min_instructions(code):
    n = len(code)
    known = [(i, c) for i, c in enumerate(code) if c != "?"]
    for p in range(1, n + 1):
        slots = [None] * p
        ok = True
        for i, c in known:
            r = i % p
            s = slots[r]
            if s is None:
                slots[r] = c
            elif s != c:
                ok = False
                break
        if ok:
            return p
    return 1  # empty / all-'?' fallback


def main():
    with open("input.txt") as f:
        code = "".join(f.read().split())
    print(min_instructions(code))


if __name__ == "__main__":
    main()
