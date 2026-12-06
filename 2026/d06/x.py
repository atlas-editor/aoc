from collections import defaultdict, deque

D = open("input.txt").read().strip()
# D = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3"""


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


def path(g, a, b):
    seen = {a}
    prev = {a: None}
    q = deque([a])
    while q:
        curr = q.popleft()
        if curr == b:
            break
        for n in g[curr]:
            if n not in seen:
                q.append(n)
                seen.add(n)
                prev[n] = curr

    p = [b]
    c = b
    while prev[c] != None:
        p.append(prev[c])
        c = prev[c]
    return list(reversed(p))


def nbrs4(p: tuple[int, int]):
    a, b = p

    yield a - 1, b
    yield a, b - 1
    yield a + 1, b
    yield a, b + 1


def extendone(g: dict[int, set[int]], p: tuple[int, int, int, int]):
    nodes = set(g.keys())
    c = 770
    r, u, l, d = p

    # vecs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    # cpos = (0, 0)

    fixed = {770: (0, 0), r: (1, 0), u: (0, 1), l: (-1, 0), d: (0, -1)}
    nodes -= {c, r, u, l, d}

    while nodes:
        # print(len(nodes))
        tofill = {}
        possiblities = defaultdict(set)
        for k, f in fixed.items():
            for n in nbrs4(f):
                if n not in fixed.values():
                    if possiblities[n]:
                        possiblities[n] &= g[k] - set(fixed.keys())
                    else:
                        possiblities[n] = g[k] - set(fixed.keys())

                    if len(possiblities[n]) == 1:
                        x = possiblities[n].pop()
                        tofill[x] = n
                        nodes -= {x}
                    # print("fill", n, "by", g[k] - set(fixed.keys()))
                    # tofill.add(n)
        fixed |= tofill
        # print(possiblities)
        # break

    #     ru = (g[r] & g[u] - {770}).pop()
    #     lu = (g[l] & g[u] - {770}).pop()
    #     ld = (g[l] & g[d] - {770}).pop()
    #     rd = (g[r] & g[d] - {770}).pop()
    #
    #     fixed |= {ru: (1, 1), lu: (-1, 1), ld: (-1, -1), rd: (1, -1)}

    # 31, 37
    # P = (47, 30)
    drp, dcp = 47 - fixed[1][0], 30 - fixed[1][1]
    # print(drp, dcp)

    print(fixed[1][0] + drp, fixed[1][1] + dcp)
    print(fixed[2][0] + drp, fixed[2][1] + dcp)
    print(fixed[3][0] + drp, fixed[3][1] + dcp)

    print("if above ok then solution:", fixed[2026][0] + drp, ",",fixed[2026][1] + dcp)
    # print(fixed[2])
    # print(fixed[3])
    # print(fixed)


def extend(g):
    c = 770
    n = g[c]

    # perms = list(permutations(n))
    perms = [
        (400, 44, 741, 1094),
        (400, 1094, 741, 44),
        (44, 400, 1094, 741),
        (44, 741, 1094, 400),
        (741, 44, 400, 1094),
        (741, 1094, 400, 44),
        (1094, 400, 44, 741),
        (1094, 741, 44, 400),
    ]
    for p in perms:
        print("perm", p)
        extendone(g, p)
        # break


def p2():
    # lights = []
    g: dict[int, set[int]] = defaultdict(set)
    for line in D.splitlines():
        a, b = line.split("-")
        a = int(a)
        bb = [int(x) for x in b.split(",")]
        g[int(a)].update(bb)
        for bbb in bb:
            g[bbb].add(a)

    print(extend(g))
    # print(g)
    # print(len(path(g, 1, 2)))
    # print(len(path(g, 1, 3)))
    # print(len(path(g, 2, 3)))
    # print(path(g, 1, 3))
    # print(path(g, 2, 3))
    # print(path(g, 770, 2))
    # print(path(g, 770, 3))
    # print(g["1"])
    # print(g["2"])
    # print(g["3"])


#     corners = []
#     for k in g:
#         if len(g[k]) == 2:
#             corners.append(k)
#
#     for a, b in product(corners, corners):
#         if a >= b:
#             continue
#         print(a, b, path(g, a, b))

# while True:
#     print("layer")
#     delete = set()
#     print(len(g))
#     if len(g) == 1:
#         print(g)
#         break
#     for k in g:
#         if len(g[k]) < 4:
#             delete.add(k)
#     print("todelete", len(delete))
#     for k in delete:
#         del g[k]
#         for _, v in g.items():
#             v.discard(k)


def p1():
    return next(iter(center(graph()).keys()))


if __name__ == "__main__":
    print(p1())
    print(p2())
