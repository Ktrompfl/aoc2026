from math import inf

from pyparsing import Keyword, OneOrMore, Suppress, Word, nums

INPUT = "input.txt"

### read and parse operations
INT = Word(nums)


@(INT + Suppress("->") + INT).set_parse_action
def replace(t):
    return lambda x: int(str(x).replace(t[0], t[1]))


@(Suppress("*") + INT).set_parse_action
def mul(t):
    return lambda x: x * int(t[0])


@(Suppress("/") + INT).set_parse_action
def div(t):
    return lambda x: x // int(t[0])


@Keyword("oct").set_parse_action
def octal(t):
    return lambda x: int(f"{x:o}")


@(Keyword("bkspc") | Keyword("bksp")).set_parse_action
def bksp(t):
    return lambda x: int(str(x)[:-1] or 0)


@INT.copy().set_parse_action
def append(t):
    return lambda x: int(f"{x}{t[0]}")


OPS = OneOrMore(
    Suppress("[") + (replace | mul | div | octal | bksp | append) + Suppress("]")
)

with open(INPUT) as f:
    ops = OPS.parse_string(f.read(), parse_all=True).as_list()


def reachable(ops, limit=inf, depth=inf):
    found = queue = {0}
    i = 0
    while queue and (i := i + 1) <= depth:
        queue = {op(x) for x in queue for op in ops if op(x) < limit}
        found, queue = found | queue, queue - found

    return found


print("part a:", sum(reachable(ops, depth=3)))
print("part b:", sum(reachable(ops, limit=10**4)))
