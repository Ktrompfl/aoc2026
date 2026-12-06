from collections import defaultdict
from math import sqrt

import numpy as np

INPUT = "input.txt"

with open(INPUT) as f:
    adj = defaultdict(set)
    for line in f:
        v, ws = line.split("-")
        v = int(v)
        ws = {int(w) for w in ws.split(",")}

        adj[v] |= ws
        for w in ws:
            adj[w].add(v)

    n = int(sqrt(len(adj)))
    A = np.zeros(
        (
            n,
            n,
        ),
        dtype=int,
    )

    rem = set(adj)
    for i, j in np.ndindex(n, n):
        deg = 4 - (i in (0, n - 1)) - (j in (0, n - 1))
        cand = {v for v in rem if len(adj[v]) == deg}
        if i:
            cand &= adj[A[i - 1, j]]
        if j:
            cand &= adj[A[i, j - 1]]
        A[i, j] = v = cand.pop()
        rem.remove(v)

    print("part a:", A[n // 2, n // 2])

    # part 2
    # y1 = np.array([11, 20])
    # y2 = np.array([10, 22])
    # y3 = np.array([12, 20])
    y1 = np.array([47, 30])
    y2 = np.array([29, 59])
    y3 = np.array([56, 35])

    x1 = np.argwhere(A == 1)
    x2 = np.argwhere(A == 2)
    x3 = np.argwhere(A == 3)
    # x4 = np.argwhere(A == 7)
    x4 = np.argwhere(A == 2026)

    X = np.vstack([x1, x2, x3])
    Y = np.vstack([y1, y2, y3])

    T = np.linalg.solve(np.column_stack([X, np.ones(3)]), Y)
    y4 = np.rint(np.append(x4, 1) @ T).astype(int)

    print(f"part b: {y4[0]},{y4[1]}")
