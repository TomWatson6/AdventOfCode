from collections import deque

input = open("input.txt").read().strip()

def parse(input: str):
    return [x.strip("[").strip("]") for x in input.split()]

def press(value, button):
    if button.startswith("*"):
        value *= int(button[1:])
    elif button.startswith("/"):
        value //= int(button[1:])
    elif "->" in button:
        left, right = button[0], button[-1]
        valStr = str(value)
        v = ""
        for vs in valStr:
            if vs == left:
                v += right
            else:
                v += vs
        value = int(v)
    elif button == "oct":
        value = int(format(value, 'o'))
    elif button == "bksp":
        value = 0 if len(str(value)) <= 1 else int(str(value)[:-1])
    else:
        value = int(str(value) + button)

    return value

def find(value, buttons, presses):
    if presses == 3:
        return [value]

    values = [value]

    for button in buttons:
        values += find(press(value, button), buttons, presses + 1)

    return values

def bfs(value, buttons):
    Q = deque([value])
    seen = set()

    while Q:
        val = Q.popleft()
        if len(str(val)) > 4:
            continue
        if val in seen:
            continue
        seen.add(val)

        for button in buttons:
            nxt = press(val, button)
            Q.append(nxt)

    return sum(seen)

def part1(input: str) -> int:
    buttons = parse(input)

    values = set(find(0, buttons, 0))

    return sum(values)

def part2(input: str) -> int:
    buttons = parse(input)

    return bfs(0, buttons)

if __name__ == "__main__":
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))















