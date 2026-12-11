import re

D = open("input.txt").read().strip()


inf = float("inf")


def merge(ranges):
    sortedranges = sorted(ranges, key=lambda x: x[0])
    curr = sortedranges[0]
    out = []
    for r in sortedranges[1:]:
        if r[0] <= curr[1] + 1:
            curr = (curr[0], max(curr[1], r[1]))
        else:
            out.append(curr)
            curr = r

    return out + [curr]


def intersect(rg1, rg2):
    a, b = sorted([rg1, rg2], key=lambda x: x[0])
    if a[1] < b[0]:
        return None
    return b[0], min(a[1], b[1])


def union(rg1, rg2):
    if rg1 is None:
        return [rg2]
    elif rg2 is None:
        return [rg1]

    r1, r2 = sorted([rg1, rg2], key=lambda x: x[0])
    if r1[1] >= r2[0] - 1:
        return [(min(r1[0], r2[0]), max(r1[1], r2[1]))]
    return [r1, r2]


def eval1(rg, c):
    # acc = acc + C
    return [(rg[0] - c, rg[1] - c)]


def eval2(rg, c1, c2):
    # acc = acc + C1 if acc < C2
    # ([a, b] & [c2, +inf)) | ([a-c1, b-c1] & (-inf, c2))
    a, b = rg
    r1 = intersect(rg, (c2, inf))
    r2 = intersect((a - c1, b - c1), (-inf, c2 - 1))
    return union(r1, r2)


def eval3(rg, c1, c2):
    # acc = acc + C1 if acc > C2
    # ([a, b] & [-inf, c2]) | ([a-c1, b-c1] & [c2+1, +inf))
    a, b = rg
    r1 = intersect(rg, (-inf, c2))
    r2 = intersect((a - c1, b - c1), (c2 + 1, inf))
    return union(r1, r2)


def eval4(rg, c):
    # acc = C - acc
    return [(c - rg[1], c - rg[0])]


def eval5(rg, c1, c2):
    # acc = C1 - acc if acc < C2
    # ([a, b] & [c2, +inf)) | ([c1-b, c1-a] & (-inf, c2-1])
    a, b = rg
    r1 = intersect(rg, (c2, inf))
    r2 = intersect((c1 - b, c1 - a), (-inf, c2 - 1))
    return union(r1, r2)


def eval6(rg, c1, c2):
    # acc = C1 - acc if acc > C2
    # ([a, b] & [-inf, c2]) | ([c1-b, c1-a] & [c2+1, inf]])
    a, b = rg
    r1 = intersect(rg, (-inf, c2))
    r2 = intersect((c1 - b, c1 - a), (c2 + 1, inf))
    return union(r1, r2)


def eval_(acc):
    for line in D.splitlines():
        line_ = line if "if" not in line else line + " else acc"
        acc = eval(line_[6:])
    return acc


def p1():
    return eval_(2026)


def p2():
    re1 = re.compile(r"acc = acc \+ (-?\d+)$")
    re2 = re.compile(r"acc = acc \+ (-?\d+) if acc < (-?\d+)")
    re3 = re.compile(r"acc = acc \+ (-?\d+) if acc > (-?\d+)")

    re4 = re.compile(r"acc = (-?\d+) - acc$")
    re5 = re.compile(r"acc = (-?\d+) - acc if acc < (-?\d+)")
    re6 = re.compile(r"acc = (-?\d+) - acc if acc > (-?\d+)")

    ranges = [(2026, 2026)]
    for line in reversed(D.splitlines()):
        lvl = []
        if (m := re1.match(line)) is not None:
            c = int(m.groups()[0])

            for rg in ranges:
                lvl.extend(eval1(rg, c))
        elif (m := re2.match(line)) is not None:
            c1 = int(m.groups()[0])
            c2 = int(m.groups()[1])

            for rg in ranges:
                lvl.extend(eval2(rg, c1, c2))
        elif (m := re3.match(line)) is not None:
            c1 = int(m.groups()[0])
            c2 = int(m.groups()[1])

            for rg in ranges:
                lvl.extend(eval3(rg, c1, c2))
        elif (m := re4.match(line)) is not None:
            c = int(m.groups()[0])

            for rg in ranges:
                lvl.extend(eval4(rg, c))
        elif (m := re5.match(line)) is not None:
            c1 = int(m.groups()[0])
            c2 = int(m.groups()[1])

            for rg in ranges:
                lvl.extend(eval5(rg, c1, c2))
        elif (m := re6.match(line)) is not None:
            c1 = int(m.groups()[0])
            c2 = int(m.groups()[1])

            for rg in ranges:
                lvl.extend(eval6(rg, c1, c2))

        ranges = merge([l for l in lvl if l is not None])

    return sum([rg[1] - rg[0] + 1 for rg in ranges])


if __name__ == "__main__":
    print(p1())
    print(p2())
