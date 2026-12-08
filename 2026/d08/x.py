D = open("input.txt").read().strip()


# len input == n0
# after k steps:
#   len == n0 + k*(k+1)/2
#   added == k elements
#       from indices 2k-2 down to k-1
#       to n0 + (k-1)*k/2 up to n0 + (k-1)*k/2 + k - 1 = n0 + k*(k+1)/2 - 1
#
#       2k-2 -> n0 + (k-1)*k/2
#       2k-3 -> n0 + (k-1)*k/2 + 1
#       2k-4 -> n0 + (k-1)*k/2 + 2
#       ...
#       k-1 -> n0 + (k-1)*k/2 + k - 1 = n0 + k*(k+1)/2 - 1


# given number N
# 1. if N < n0 done; else find k, s.t., a = n0 + (k-1)*(k)/2 < N < n0 + k*(k+1)/2 = b
# 2. let c = N - a
# 3. let d = 2k-2-c
# 4. chat at N == char at d
# 5. repeat if d >= n0


def findchar(N, n0):

    def findk(x):
        k = 1
        while True:
            if n0 + ((k - 1) * k) // 2 <= x < n0 + (k * (k + 1)) // 2:
                return k
            k += 1

    while N >= n0:
        k = findk(N)
        a = n0 + ((k - 1) * k) // 2
        c = N - a
        d = 2 * k - 2 - c
        N = d

    return N


def p(offset=0):
    seed, start, lenght = [line.split(":")[1].strip() for line in D.splitlines()]
    start = int(start)
    lenght = int(lenght)

    res = ""
    for i in range(start + offset - 1, start + offset + lenght - 1):
        res += seed[findchar(i, len(seed))]

    return res


def p1():
    return p()


def p2():
    return p(100000000000000)


if __name__ == "__main__":
    print(p1())
    print(p2())
