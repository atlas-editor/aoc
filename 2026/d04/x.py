D = open("input.txt").read().strip()


def cons(bc, i):
    j = 0
    s = list("?" * i)
    while i * j < len(bc):
        p = bc[i * j : i * (j + 1)]
        for k, c in enumerate(p):
            if c != "?" and s[k] == "?":
                s[k] = c
            elif c != "?" and s[k] != "?" and c != s[k]:
                return False
        j += 1
    return True


def p1():
    a = 0
    for line in D.splitlines():
        for i in range(1, len(line) + 1):
            if cons(line, i):
                a += i
                break

    return a


def p2():
    bc = D.replace("\n", "")
    for i in range(1, len(bc)):
        if cons(bc, i):
            return i


if __name__ == "__main__":
    print(p1())
    print(p2())
