import re

D = open("input.txt").read().strip()
B = re.findall(r"\[(.*?)\]", D)


def do(b, num):
    if b == "bksp":
        return num // 10
    if b == "oct":
        return int(oct(num)[2:])
    if "->" in b:
        x, y = b.split("->")
        return int(str(num).replace(x, y))
    if "*" in b:
        return num * int(b[1:])
    if "/" in b:
        return num // int(b[1:])
    return num * 10 + int(b)


def bp(num):
    s = set()
    for b in B:
        tmp = do(b, num)
        if tmp >= 10_000:
            tmp = num
        s.add(tmp)
    return s


def p1():
    s = {0}
    for _ in range(3):
        for i in s.copy():
            s |= bp(i)

    return sum(s)


def p2():
    g = {}
    for i in range(10_000):
        g[i] = bp(i)

    seen = {0}
    q = [0]
    while q:
        curr = q.pop()
        for n in g[curr]:
            if n not in seen:
                seen.add(n)
                q.append(n)

    return sum(seen)

def p2_2():
    # another much simpler solution
    s = {0}
    p = set()
    while True:
        new = s - p
        if not new:
            break
        for i in new:
            s |= bp(i)
            p.add(i)

    return sum(s)

if __name__ == "__main__":
    print(p1())
    print(p2())
