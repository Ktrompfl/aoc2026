WAYPOINTS = ["r", "o", "y", "g", "b", "v"]
LOOKUP = {w: i for (i, w) in enumerate(WAYPOINTS)}


def distance(path: list[str]):
    path = ["r"] + path
    path = [LOOKUP[i] for i in path]

    total = 0
    for i in range(len(path) - 1):
        prev = path[i]
        next = path[i + 1]
        total += next - prev if prev < next else len(WAYPOINTS) + next - prev

    return total


with open("input.txt") as f:
    text = f.read().strip()
    path = list(text)

    # part 1
    print(distance(path))

    # part 2
    WEIGHT = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}
    rearranged = sorted(text, key=lambda x: WEIGHT[x])
    print(distance(rearranged))
