from collections import defaultdict
from itertools import permutations

D = open("input.txt").read().strip()


def graph():
    g: dict[int, set[int]] = defaultdict(set)
    for line in D.splitlines():
        a, b = line.split("-")
        a = int(a)
        nbrs = [int(x) for x in b.split(",")]
        g[a].update(nbrs)
        for n in nbrs:
            g[n].add(a)

    return g


def center(g):
    while True:
        layer = set()
        if len(g) == 1:
            return g
        for k in g:
            if len(g[k]) < 4:
                layer.add(k)
        for k in layer:
            del g[k]
            for v in g.values():
                v.discard(k)


def nbrs4(p: tuple[int, int]):
    a, b = p

    yield a - 1, b
    yield a, b - 1
    yield a + 1, b
    yield a, b + 1


def extendperm(g: dict[int, set[int]], p: tuple[int, int, int, int]):
    unused = set(g.keys())
    c = 1
    r, u, l, d = p

    fixed = {c: (47, 30), r: (48, 30), u: (47, 31), l: (46, 30), d: (47, 29)}
    unused -= {c, r, u, l, d}

    while unused:
        matched = {}
        opts = defaultdict(lambda: unused.copy())
        for k, f in fixed.items():
            for n in nbrs4(f):
                if n not in fixed.values():
                    opts[n] &= g[k] - set(fixed.keys())
                    if len(opts[n]) == 1:
                        x = opts[n].pop()
                        matched[x] = n
                        unused -= {x}
        fixed |= matched
        if not matched:
            return None

    if fixed[2] == (29, 59) and fixed[3] == (56, 35):
        return f"{fixed[2026][0]},{fixed[2026][1]}"


def extend(g):
    c = 1
    for p in permutations(g[c]):
        r = extendperm(g, p)
        if r != None:
            return r


def p2():
    return extend(graph())


def p1():
    return next(iter(center(graph()).keys()))


if __name__ == "__main__":
    print(p1())
    print(p2())
