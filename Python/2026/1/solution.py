from collections import Counter

input = open("input.txt").read().strip()

def parse(input: str):
    return [int(x) for x in input.split("\n")]

def part1(input: str) -> int:
    counts = Counter(parse(input))
    greatest = [x[0] for x in counts.most_common(3)]

    return greatest[0] * greatest[1] * greatest[2]

def part2(input: str) -> int:
    counts = Counter(parse(input))
    lowest = [x[0] for x in sorted(counts.items(), key=lambda k: k[1])][:3]

    return lowest[0] * lowest[1] * lowest[2]

if __name__ == "__main__":
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))















