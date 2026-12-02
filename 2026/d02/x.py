D = open("input.txt").read().strip()
STATES = "roygbv"


def _traverse(path):
    pos = 1
    dpos = 0
    while True:
        c = STATES[pos % 6]
        if c == path[dpos]:
            dpos += 1
            if dpos >= len(D):
                return pos
        pos += 1


def p1():
    return _traverse(D)


def p2():
    order = "rvbgyo"
    orderedd = sorted(D, key=lambda x: order.index(x))
    return _traverse(orderedd)


if __name__ == "__main__":
    print(p1())
    print(p2())
