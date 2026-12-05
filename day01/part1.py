from collections import Counter


def main():
    with open("input.txt") as f:
        ids = [int(line) for line in f if line.strip()]

    counts = Counter(ids)
    top3 = counts.most_common(3)

    result = 1
    for id_, _ in top3:
        result *= id_
    print(result)


if __name__ == "__main__":
    main()
