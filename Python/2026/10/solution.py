from collections import deque
import math
from heapq import heappop, heappush

input = open("input.txt").read().strip()

def parse(input: str):
    grids = input.split("\n\n")

    for i in range(len(grids)):
        grids[i] = [list(x) for x in grids[i].splitlines()]

    return grids

def bfs(grid, start, dest, DP):
    if start in DP:
        return DP[start]

    queue = deque([(start, 0)])
    seen = set()

    while queue:
        (r, c), d = queue.popleft()

        if grid[r][c] == dest:
            DP[start] = (d, (r, c))
            return d, (r, c)

        if (r, c) in seen:
            continue
        seen.add((r, c))

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            rr = r + dr
            cc = c + dc

            if 0 <= rr < len(grid) and 0 <= cc < len(grid[0]) and grid[rr][cc] != '#':
                queue.append(((rr, cc), d + 1))

    return 0

def heuristic(grid, pos, DP):
    totals = []

    for i in range(len(pos)):
        d, _ = bfs(grid, pos[i], 'S', DP)
        totals.append(d)

    return max(totals)

def dijkstras(grid, starts, dests, DP):
    queue = []
    heappush(queue, (heuristic(grid, starts, DP), 0, starts))
    seen = set()

    while queue:
        _, d, pos = heappop(queue)

        if all(grid[r][c] == 'S' for r, c in pos):
            return d

        if tuple(pos) in seen:
            continue
        seen.add(tuple(pos))

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            new_pos = list(pos)

            for i, (r, c) in enumerate(pos):
                rr = r + dr
                cc = c + dc

                if 0 <= rr < len(grid) and 0 <= cc < len(grid[0]) and grid[rr][cc] != '#':
                    new_pos[i] = (rr, cc)

            heappush(queue, ((d + heuristic(grid, new_pos, DP), d + 1, new_pos)))

    return 0

def find_starts(grid):
    starts = []

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == '@':
                starts.append((r, c))

    return starts

def part1(input: str) -> int:
    grids = parse(input)
    distances = []

    for grid in grids:
        total = 0
        starts = find_starts(grid)

        for start in starts:
            dist, _ = bfs(grid, start, 'S', {})
            total += dist

        distances.append(total)

    return math.prod(distances)

def part2(input: str) -> int:
    grids = parse(input)
    distances = []

    for grid in grids:
        starts = find_starts(grid)
        dests = []

        for start in starts:
            _, coord = bfs(grid, start, 'S', {})
            dests.append(coord)

        dist = dijkstras(grid, starts, dests, {})
        distances.append(dist)

    return math.prod(distances)

if __name__ == "__main__":
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))















