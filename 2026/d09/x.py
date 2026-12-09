from copy import deepcopy

D = open("input.txt").read().strip()
G = D.splitlines()
R = len(G)
C = len(G[0])


def nbrs(r, c):
    yield r - 1, c
    yield r, c - 1
    yield r, c + 1
    yield r + 1, c


def inbound(r, c):
    return 0 <= r < R and 0 <= c < C


def deduce(g, r, c):
    def nono(r, c):
        return not inbound(r, c) or g[r][c] == "#"

    u, l, ri, d = list(nbrs(r, c))
    ut, lt, rit, dt = None, None, None, None
    if inbound(*u):
        ut = g[u[0]][u[1]]
    if inbound(*l):
        lt = g[l[0]][l[1]]
    if inbound(*ri):
        rit = g[ri[0]][ri[1]]
    if inbound(*d):
        dt = g[d[0]][d[1]]

    p = {"|", "-", "F", "7", "L", "J"}

    if nono(*u) or ut in {"-", "L", "J"}:
        p -= {"|", "L", "J"}
    if nono(*l) or lt in {"|", "J", "7"}:
        p -= {"-", "7", "J"}
    if nono(*ri) or rit in {"|", "F", "L"}:
        p -= {"-", "F", "L"}
    if nono(*d) or dt in {"-", "F", "7"}:
        p -= {"|", "F", "7"}

    if inbound(*u) and ut in {"|", "F", "7"}:
        p -= {"-", "F", "7"}
    if inbound(*l) and lt in {"-", "F", "L"}:
        p -= {"|", "F", "L"}
    if inbound(*ri) and rit in {"-", "7", "J"}:
        p -= {"|", "7", "J"}
    if inbound(*d) and dt in {"|", "L", "J"}:
        p -= {"-", "L", "J"}

    return p


def extend(g):
    gg = deepcopy(g)

    while True:
        cont = False
        for r in range(R):
            for c in range(C):
                if gg[r][c] != ".":
                    continue

                t = deduce(gg, r, c)
                if len(t) == 0:
                    return None
                if len(t) == 1:
                    cont = True
                    gg[r][c] = t.pop()
        if not cont:
            break

    return gg


def hascycle(g):
    def _dirs(t):
        if t == "|":
            return [(-1, 0), (1, 0)]
        if t == "-":
            return [(0, -1), (0, 1)]
        if t == "F":
            return [(1, 0), (0, 1)]
        if t == "7":
            return [(1, 0), (0, -1)]
        if t == "L":
            return [(-1, 0), (0, 1)]
        if t == "J":
            return [(-1, 0), (0, -1)]

    def _nbrs(r, c):
        t = g[r][c]
        for dr, dc in _dirs(t):
            nr, nc = r + dr, c + dc

            assert not inbound(nr, nc) or g[nr][nc] != "#"

            if inbound(nr, nc) and g[nr][nc] != ".":
                yield nr, nc

    seen = set()
    for r in range(R):
        for c in range(C):
            if (r, c) in seen or g[r][c] in [".", "#"]:
                continue
            start = (r, c)
            seen.add(start)
            snbrs = list(_nbrs(r, c))

            if not snbrs:
                continue

            i = 0
            seen.add(snbrs[0])
            q = snbrs[:1]
            while q:
                curr = q.pop()
                for n in _nbrs(*curr):
                    if n == start:
                        i += 1
                    if i > 1:
                        return True
                    if n in seen:
                        continue
                    seen.add(n)
                    q.append(n)

    return False


def printg(g):
    for r in range(R):
        for c in range(C):
            print(g[r][c], end="")
        print()


def cost(g):
    cost_ = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

    res = 0
    for r in range(R):
        for c in range(C):
            t = g[r][c]
            f = r + 1 + c * 1000
            tc = cost_.get(t, 0) * f
            res += tc

    return res


def force(g):
    g_ = extend(g)
    if g_ is None:
        return None

    m = {}
    for r in range(R):
        for c in range(C):
            if g_[r][c] != ".":
                continue
            t = deduce(g_, r, c)
            m[(r, c)] = t

    mm = deepcopy(m)
    for k, t in m.items():
        r, c = k
        for tt in t:
            gg = deepcopy(g_)
            gg[r][c] = tt
            gg = extend(gg)

            if gg is None or hascycle(gg):
                mm[k] -= {tt}

    gg = deepcopy(g_)
    for k, t in mm.items():
        r, c = k
        if len(t) == 1:
            gg[r][c] = list(t)[0]

    return extend(gg)


def p1():
    g = [[c for c in line] for line in G]
    return cost(extend(g))


def p2():
    g = [[c for c in line] for line in G]

    while True:
        g = force(g)
        if all(c != "." for row in g for c in row):
            break

    return cost(g)


if __name__ == "__main__":
    print(p1())
    print(p2())
