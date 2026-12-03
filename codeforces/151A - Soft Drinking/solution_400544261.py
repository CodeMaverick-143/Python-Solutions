# 151A - Soft Drinking
# https://codeforces.com/contest/151/problem/A
# Submission 400544261 | PyPy 3-64 | 156 ms, 0 KB

n, k, l, c, d, p, nl, np = map(int, input().split())

drink = (k * l) // nl
lime = c * d
salt = p // np

answer = min(drink, lime, salt) // n

print(answer)
