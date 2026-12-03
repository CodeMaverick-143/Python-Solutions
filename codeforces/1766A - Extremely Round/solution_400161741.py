# 1766A - Extremely Round
# https://codeforces.com/contest/1766/problem/A
# Submission 400161741 | PyPy 3-64 | 78 ms, 2900 KB

t = int(input())

for _ in range(t):
    n = int(input())

    if n > 0 and n <= 9:
        print(n)
    else:
        total = 9
        step = 10
        while step <= n:
            total += min(9, n // step)
            step *= 10
        print(total)