import numpy as np

with open("input.txt") as f:
    ids = np.array([int(line) for line in f])
    counts = np.bincount(ids)

    # part 1
    max3 = np.argpartition(counts, -3)[-3:]
    print(np.prod(max3))

    # part 2
    counts = np.where(counts == 0, -9223372036854775808, -counts)
    min3 = np.argpartition(counts, -3)[-3:]
    print(np.prod(min3))
