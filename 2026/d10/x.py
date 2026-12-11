from collections import defaultdict, deque
from collections.abc import Iterator
from heapq import heappop, heappush

D = open("input.txt").read().strip()
Gs = [[list(line) for line in g.splitlines()] for g in D.split("\n\n")]


def nbrs(g, r, c):
    R = len(g)
    C = len(g[0])
    for dr, dc in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C and g[nr][nc] in [".", "S", "@"]:
            yield nr, nc


def dirs(g, r, c) -> Iterator[tuple[int, int]]:
    R = len(g)
    C = len(g[0])
    for dr, dc in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < R and 0 <= nc < C and g[nr][nc] in [".", "S", "@"]:
            yield dr, dc


def moverobot(g, r, c, dir) -> tuple[int, int]:
    R = len(g)
    C = len(g[0])
    dr, dc = dir
    nr, nc = r + dr, c + dc
    if 0 <= nr < R and 0 <= nc < C and g[nr][nc] in [".", "S", "@"]:
        return nr, nc
    else:
        return r, c


def shortestpath(g, robr, robc):
    assert g[robr][robc] != "#"
    if g[robr][robc] == "S":
        return 0
    rob = (robr, robc)
    seen = {rob}
    q = [rob]
    prev = {rob: None}
    while q:
        r, c = q.pop()
        if g[r][c] == "S":
            break
        for n in nbrs(g, r, c):
            if n not in seen:
                prev[n] = (r, c)
                q.append(n)
                seen.add(n)
    curr = (r, c)
    d = -1
    while curr is not None:
        d += 1
        curr = prev[curr]
    return d


def p1():
    ans = 1
    for g in Gs:
        R = len(g)
        C = len(g[0])
        mini = 0
        for r in range(R):
            for c in range(C):
                if g[r][c] == "@":
                    mini += shortestpath(g, r, c)

        ans *= mini

    return ans


def p2():
    ans = 1
    for g in Gs:
        robots = []
        R = len(g)
        C = len(g[0])
        for r in range(R):
            for c in range(C):
                if g[r][c] == "@":
                    robots.append((r, c))

        def h(robots_):
            return max(shortestpath(g, rob[0], rob[1]) for rob in robots_)

        robots = tuple(robots)
        gscore = defaultdict(lambda: float("inf"))
        gscore[robots] = 0
        prev = {robots: None}
        fscore = defaultdict(lambda: float("inf"))
        fscore[robots] = h(robots)
        q = [(fscore[robots], robots)]
        while q:
            _, currrobots = heappop(q)
            if all(g[r][c] == "S" for r, c in currrobots):
                break

            for dir in {
                dir for r, c in currrobots for dir in dirs(g, r, c) if dir is not None
            }:
                newrobots = []
                for cr, cc in currrobots:
                    newrobots.append(moverobot(g, cr, cc, dir))
                newrobots = tuple(newrobots)

                alt = gscore[currrobots] + 1
                if alt < gscore[newrobots]:
                    prev[newrobots] = currrobots
                    gscore[newrobots] = alt
                    heappush(q, (alt + h(newrobots), newrobots))

        d = -1
        curr = currrobots
        path = deque()
        while curr is not None:
            path.appendleft(curr)
            d += 1
            curr = prev[curr]

        ans *= d

    return ans


if __name__ == "__main__":
    print(p1())
    print(p2())
