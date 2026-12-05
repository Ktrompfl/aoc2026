COLORS = {"r", "o", "y", "g", "b", "v"}
INVALID = "?"


def instructions(line):
    line = line.rstrip("\n").strip(INVALID)
    n = len(line)

    for cost in range(1, n + 1):
        word = list(line[:cost])

        valid = True
        for pos, target in enumerate(line):
            offset = pos % cost
            current = word[offset]
            if target == INVALID or target == current:
                continue
            if current == INVALID:
                word[offset] = target
            else:
                valid = False
                break

        if valid:
            print(f"{line} covered by {''.join(word)}")
            return cost

    return 1


with open("input.txt") as f:
    # total1 = sum(instructions(l) for l in f)

    text = f.read().replace("\n", "")
    print(text, len(text))
    total2 = instructions(text)

    print(total2)
