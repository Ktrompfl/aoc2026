import numpy as np

INPUT = "input.txt"

with open(INPUT) as f:
    strs = [line.split() for line in f if line.strip()]

dsts = sorted({w for s in strs for w in s if w.isupper()})
idx = {d: i for i, d in enumerate(dsts)}

A = np.zeros((len(strs), len(dsts)))
B = np.zeros((len(strs), 2))

for i, s in enumerate(strs):
    match s:
        case [dst, "is", "at", xy]:
            # dst = xy
            A[i, idx[dst]] = 1
            B[i] = [int(c) for c in xy.split(",")]
        case [dst, "is", dxy, "from", src]:
            # dst - src = dxy
            A[i, idx[dst]] = 1
            A[i, idx[src]] = -1
            B[i] = [int(c) for c in dxy.split(",")]
        case [dst, "is", "between", a, "and", b]:
            # 2 dst - a - b = 0
            A[i, idx[dst]] = 2
            A[i, idx[a]] -= 1
            A[i, idx[b]] -= 1
        case _:
            raise ValueError(s)

pos = np.rint(np.linalg.lstsq(A, B)[0]).astype(int)

xa, ya = pos[idx["SHOVEL"]]
print(f"part a: {xa},{ya}")

xb, yb = pos[idx["X"]]
print(f"part b: {xb},{yb}")
