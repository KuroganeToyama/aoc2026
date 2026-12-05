def min_instructions(code):
    n = len(code)
    for p in range(1, n + 1):
        ok = True
        for r in range(p):
            known = {c for c in code[r::p] if c != "?"}
            if len(known) > 1:
                ok = False
                break
        if ok:
            return p
    return 1  # empty line fallback


def main():
    with open("input.txt") as f:
        lines = [line.strip() for line in f if line.strip()]
    print(sum(min_instructions(line) for line in lines))


if __name__ == "__main__":
    main()
