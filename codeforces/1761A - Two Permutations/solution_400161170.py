# 1761A - Two Permutations
# https://codeforces.com/contest/1761/problem/A
# Submission 400161170 | PyPy 3-64 | 187 ms, 3600 KB

t = int(input())

for _ in range(t):
    n, a, b = map(int, input().split())

    if a == n and b == n:
        print("YES")
    elif a + b <= n - 2:
        print("YES")
    else:
        print("NO")
