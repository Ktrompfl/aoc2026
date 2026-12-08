from math import isqrt

INPUT = "input.txt"


def char(seed: str, pos: int) -> str:
    # write pw = seed + s and T(k) = k(k+1)/2, for k >= 0, then
    # s[T(k)], s[T(k)+1], ..., s[T(k)+k] = pw[2k], pw[2k-1], ..., pw[k]
    # i.e. s[T(k) + i] = pw[2k - i] for 0 <= i <= k
    while pos >= len(seed):
        m = pos - len(seed)  # position in s
        # solve m = T(k) + i for 0 <= i <= k
        k = (isqrt(8 * m + 1) - 1) // 2  # largest k with T(k) <= m
        i = m - k * (k + 1) // 2
        pos = 2 * k - i
    return seed[pos]


def generate(seed: str, start: int, length: int) -> str:
    return "".join(char(seed, pos) for pos in range(start, start + length))


with open(INPUT) as f:
    kw = dict(l.split(":") for l in f if l.strip())
    seed = kw["Seed"].strip()
    start = int(kw["Password start"]) - 1
    length = int(kw["Password length"])

    print(f"part a: {generate(seed, start, length)}")
    print(f"part b: {generate(seed, start + 100000000000000, length)}")
