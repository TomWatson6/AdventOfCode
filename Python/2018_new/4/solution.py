from collections import defaultdict, Counter

input = open("input.txt").read().strip()

def parse(input: str):
    for line in input.splitlines():
        left, right = line.split("] ")
        date, time = left.lstrip("[").split()
        index = -1
        action = ""

        if right.startswith("Guard"):
            right = right.lstrip("Guard #")
            right = right.split()
            index, action = int(right[0]), " ".join(right[1:])
        else:
            action = right

        if index != -1:
            yield date, time, index, action
        else:
            yield date, time, action

def part1(input: str) -> int:
    timeline = list(parse(input))
    timeline = sorted(timeline, key = lambda t: (t[0], t[1]))
    sleeps = defaultdict(Counter)
    guard = -1
    sleep_at = 0

    for date, time, *action in timeline:
        if len(action) == 2:
            guard = action[0]
            continue

        if action[0] == "falls asleep":
            sleep_at = int(time.split(":")[1])
        elif action[0] == "wakes up":
            for i in range(sleep_at, int(time.split(":")[1])):
                sleeps[guard][i] += 1
        else:
            assert False, action

    guard, counts = max(sleeps.items(), key = lambda k: sum(k[1].values()))
    minute = max(counts.items(), key = lambda k: k[1])[0]

    return guard * minute

def part2(input: str) -> int:
    timeline = list(parse(input))
    timeline = sorted(timeline, key = lambda t: (t[0], t[1]))
    sleeps = defaultdict(Counter)
    guard = -1
    sleep_at = 0

    for date, time, *action in timeline:
        if len(action) == 2:
            guard = action[0]
            continue

        if action[0] == "falls asleep":
            sleep_at = int(time.split(":")[1])
        elif action[0] == "wakes up":
            for i in range(sleep_at, int(time.split(":")[1])):
                sleeps[guard][i] += 1
        else:
            assert False, action

    guard, minute, times = 0, 0, 0

    for g, counts in sleeps.items():
        m, amt = max(counts.items(), key = lambda k: k[1])
        if amt > times:
            times = amt
            minute = m
            guard = g

    return guard * minute

if __name__ == "__main__":
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))















