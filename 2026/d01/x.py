import re
from collections import Counter

D = open("input.txt").read().strip()
I = [int(a) for a in re.findall(r"-?\d+", D)]
MC = Counter(I).most_common()


def p1():
    c = [m for m, _ in MC[:3]]
    print(c[0] * c[1] * c[2])


def p2():
    c = [m for m, _ in MC[-3:]]
    print(c[0] * c[1] * c[2])


if __name__ == "__main__":
    p1()
    p2()
