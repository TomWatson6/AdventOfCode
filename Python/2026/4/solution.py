
input = open("input.txt").read().strip()

def parse(input: str):
    return input.splitlines()

def check(barcode, segment):
    value = list(segment)

    for offset in range(0, len(barcode), len(segment)):
        for i in range(len(segment)):
            if offset + i < 0 or offset + i > len(barcode) - 1:
                continue
            if value[i] != barcode[offset + i] and barcode[offset + i] != '?':
                if value[i] == '?':
                    value[i] = barcode[offset + i]
                else:
                    break
        else:
            continue

        break
    else:
        return True

    return False

def scan(barcode):
    length = 1

    while length < len(barcode):
        segment = barcode[:length]
        if check(barcode, segment):
            return length

        length += 1

    return len(barcode)

def part1(input: str) -> int:
    barcodes = parse(input)
    total = 0

    for barcode in barcodes:
        total += scan(barcode)

    return total

def part2(input: str) -> int:
    barcodes = parse(input)
    barcode = "".join(barcodes)

    total = scan(barcode)

    return total

if __name__ == "__main__":
    print("Part 1:", part1(input))
    print("Part 2:", part2(input))















