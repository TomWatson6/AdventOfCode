
input = open("input.txt").read().strip()

def parse(input: str):
    return [list(x) for x in input.strip().splitlines()]

def part1(input: str) -> int:
    grid = parse(input)

    trees = [(r, c) for r in range(len(grid)) for c in range(len(grid[0])) if grid[r][c] == '#']
    pairs = set()

    for i in range(len(trees) - 1):
        for j in range(i + 1, len(trees)):
            r1, c1 = trees[i]
            r2, c2 = trees[j]
            if r1 == r2 and c1 != c2:
                pairs.add((trees[i], trees[j]))

            if r1 != r2:
                break

    pairs = list(pairs)

    squares = 0

    for i in range(len(pairs) - 1):
        for j in range(i, len(pairs)):
            if pairs[i][0][1] == pairs[j][0][1] and pairs[i][1][1] == pairs[j][1][1]:
                if pairs[i][1][1] - pairs[i][0][1] == pairs[j][0][0] - pairs[i][0][0]:
                    squares += 1

    return squares

def add(v1, v2):
    return (v1[0] + v2[0], v1[1] + v2[1])

def subtract(v1, v2):
    return (v1[0] - v2[0], v1[1] - v2[1])

def rotate(v):
    return (v[1], -v[0])

def part2(input: str) -> int:
    grid = parse(input)
    trees = [(r, c) for r in range(len(grid)) for c in range(len(grid[0])) if grid[r][c] == '#']
    squares = set()

    for i in range(len(trees) - 1):
        for j in range(i + 1, len(trees)):
            t1 = trees[i]
            t2 = trees[j]
            vec = rotate(subtract(t2, t1))
            t3 = add(t2, vec)
            if t3 not in trees:
                continue
            vec = rotate(vec)
            t4 = add(t3, vec)
            if t4 not in trees:
                continue
            squares.add(tuple(sorted([t1, t2, t3, t4])))

    return len(squares)

if __name__ == "__main__":
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))















