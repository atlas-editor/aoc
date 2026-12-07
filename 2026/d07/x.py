import re
from collections import defaultdict, deque

from z3 import Real, Solver

D = open("input.txt").read().strip()

re1 = re.compile(r"([A-Z]+) is at (.+)")
re2 = re.compile(r"([A-Z]+) is (.+) from ([A-Z]+)")
re3 = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


def ints(s):
    return [int(x) for x in re.findall(r"-?\d+", s)]


def p1():
    g = defaultdict(set)
    for line in D.splitlines():
        if m := re1.match(line):
            pt = m.groups()[0]
            g[pt] = set()
        if m := re2.match(line):
            pt = m.groups()[0]
            g[pt] = {m.groups()[2]}
        if m := re3.match(line):
            pt = m.groups()[0]
            g[pt] = {m.groups()[1], m.groups()[2]}

    seen = {k for k, v in g.items() if len(v) == 0}
    q = deque(seen)
    tsort = []
    while q:
        curr = q.popleft()
        tsort.append(curr)
        for k, v in g.items():
            if k not in seen and v.issubset(seen):
                seen.add(k)
                q.append(k)

    lines = [line for line in D.splitlines() if re.findall(r"[A-Z]+", line)[0] in tsort]
    lines.sort(key=lambda x: tsort.index(re.findall(r"[A-Z]+", x)[0]))

    loc = {}
    for line in lines:
        if m := re1.match(line):
            pt = m.groups()[0]
            loc[pt] = tuple(ints(line))
        if m := re2.match(line):
            pt = m.groups()[0]
            if m.groups()[2] not in loc:
                continue
            prev = loc[m.groups()[2]]
            d = ints(line)
            loc[pt] = (prev[0] + d[0], prev[1] + d[1])
        if m := re3.match(line):
            pt = m.groups()[0]
            a, b = m.groups()[1], m.groups()[2]
            if a not in loc or b not in loc:
                continue
            loc[pt] = ((loc[a][0] + loc[b][0]) // 2, (loc[a][1] + loc[b][1]) // 2)

    return f"{loc['SHOVEL'][0]},{loc['SHOVEL'][1]}"


def p2():
    vars = {
        nn: Real(nn) for n in re.findall(r"[A-Z]+", D) for nn in [n + "_0", n + "_1"]
    }

    solver = Solver()
    for line in D.splitlines():
        nums = ints(line)
        if m := re1.match(line):
            x = m.groups()[0]

            solver.add(vars[x + "_0"] == nums[0])
            solver.add(vars[x + "_1"] == nums[1])
        elif m := re2.match(line):
            x = m.groups()[0]
            y = m.groups()[2]

            solver.add(vars[x + "_0"] == vars[y + "_0"] + nums[0])
            solver.add(vars[x + "_1"] == vars[y + "_1"] + nums[1])
        elif m := re3.match(line):
            x = m.groups()[0]
            y = m.groups()[1]
            z = m.groups()[2]

            solver.add(2 * vars[x + "_0"] == vars[y + "_0"] + vars[z + "_0"])
            solver.add(2 * vars[x + "_1"] == vars[y + "_1"] + vars[z + "_1"])

    solver.check()
    m = solver.model()
    return f"{m[vars['X_0']]},{m[vars['X_1']]}"


if __name__ == "__main__":
    print(p1())
    print(p2())
