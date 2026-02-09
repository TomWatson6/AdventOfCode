from collections import Counter, deque

input = open("input.txt").read().strip()

def parse(input: str):
    return [tuple(list(map(int, coords))) for coords in [x.split(", ") for x in input.splitlines()]]

def man_dist(c1, c2):
    return abs(c1[0] - c2[0]) + abs(c1[1] - c2[1])

def get_chr(c, coords):
    return chr(coords.index(min(coords, key = lambda k: man_dist(k, c))) + ord('a'))

def generate_grid(coords):
    low_x = min(coords, key = lambda k: k[0])[0] 
    low_y = min(coords, key = lambda k: k[1])[1]
    high_x = max(coords, key = lambda k: k[0])[0]
    high_y = max(coords, key = lambda k: k[1])[1]

    grid = {}

    for x in range(low_x, high_x + 1):
        for y in range(low_y, high_y + 1):
            dists = Counter()

            for c in coords:
                dists[man_dist(c, (x, y))] += 1

            smallest = min(dists.items(), key = lambda k: k[0])

            if smallest[1] > 1:
                grid[(x, y)] = '#'
            else:
                grid[(x, y)] = get_chr((x, y), coords)

    return grid

def bfs(start, coords, less_than):
    queue = deque([start])
    seen = set()
    total = 0

    while queue:
        (x, y) = queue.popleft()

        if sum(man_dist(c, (x, y)) for c in coords) >= less_than:
            continue

        if (x, y) in seen:
            continue

        seen.add((x, y))

        total += 1

        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            xx = x + dx
            yy = y + dy

            queue.append((xx, yy))

    return total

def escape(c, grid, coords):
    low_x = min(grid.keys(), key = lambda k: k[0])[0]
    high_x = max(grid.keys(), key = lambda k: k[0])[0]
    low_y = min(grid.keys(), key = lambda k: k[1])[1]
    high_y = max(grid.keys(), key = lambda k: k[1])[1]

    char = get_chr(c, coords)

    queue = deque([c])
    seen = set()

    while queue:
        x, y = queue.popleft()

        if x < low_x or x > high_x or y < low_y or y > high_y:
            return True

        if (x, y) in seen:
            continue

        seen.add((x, y))

        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            xx = x + dx
            yy = y + dy

            if (xx, yy) not in grid or grid[(xx, yy)] == char or (xx, yy) == c:
                queue.append((xx, yy))

    return False

def part1(input: str) -> int:
    coords = parse(input)
    grid = generate_grid(coords)
    areas = []

    for c in coords:
        char = get_chr(c, coords)
        area = len([v for v in grid.values() if v == char])

        if not escape(c, grid, coords):
            areas.append(area)

    return max(areas)

def part2(input: str) -> int:
    coords = parse(input)
    grid = generate_grid(coords)

    low_x = min(grid.keys(), key = lambda k: k[0])[0]
    high_x = max(grid.keys(), key = lambda k: k[0])[0]
    mid_x = (low_x + high_x) // 2

    low_y = min(grid.keys(), key = lambda k: k[1])[1]
    high_y = max(grid.keys(), key = lambda k: k[1])[1]
    mid_y = (low_y + high_y) // 2

    total = bfs((mid_x, mid_y), coords, 10000 if len(coords) > 10 else 32)

    return total

if __name__ == "__main__":
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))















