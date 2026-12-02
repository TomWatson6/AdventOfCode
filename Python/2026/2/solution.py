
input = open("input.txt").read().strip()

def parse(input: str):
    return input

colours = "roygbv"

def part1(input: str) -> int:
    seq = parse(input)
    total = 0
    ptr = 0

    for s in seq:
        moves = 0

        while True:
            ptr = (ptr + 1) % len(colours)
            moves += 1

            if s == colours[ptr]:
                total += moves
                break

    return total

def get_next(seq, pos, curr):
    if seq[pos] == curr or pos == len(seq) - 1:
        return pos

    i = int(pos)

    while i < len(seq) - 1:
        i += 1
        if seq[i] == curr:
            return i

    c = colours[(colours.index(curr) - 1) % len(colours)]
    return get_next(seq, pos, c)

def part2(input: str) -> int:
    seq = parse(input)
    total = 0
    ptr = 0
    i = 0

    while i < len(seq):
        moves = 0
        nxt = get_next(seq, i, colours[ptr])

        while True:
            ptr = (ptr + 1) % len(colours)
            moves += 1

            if seq[nxt] == colours[ptr]:
                total += moves
                break

        if nxt == i:
            i += 1
            continue

        seq = seq[:nxt] + seq[nxt + 1:]

    return total

if __name__ == "__main__":
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))















