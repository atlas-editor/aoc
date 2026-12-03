D = open("input.txt").read().strip()
G = D.splitlines()
R, C = len(G), len(G[0])


def fc(r, c, p1=True):
    lim = r+1
    if not p1:
        lim = R
    for rr in range(r, lim):
        for cc in range(c + 1, C):
            if G[rr][cc] == "#":
                yield (rr, cc)


def istree(r, c):
    return 0 <= r < R and 0 <= c < C and G[r][c] == "#"


def p(p1):
    trees = []
    for r in range(R):
        for c in range(C):
            if G[r][c] == "#":
                trees.append((r, c))

    squares = set()
    T = len(trees)
    for t0 in range(T):
        r, c = trees[t0]

        for cr, cc in fc(r, c, p1):
            dr, dc = cr - r, cc - c

            # (r,c), (cr, cc)
            # (r+dc, c-dr), (cr+dc, cc-dr)

            if istree(r + dc, c - dr) and istree(cr + dc, cc - dr):
                squares.add(
                    tuple(
                        sorted([(r, c), (cr, cc), (r + dc, c - dr), (cr + dc, cc - dr)])
                    )
                )

    return len(squares)


if __name__ == "__main__":
    print(p(True))
    print(p(False))
