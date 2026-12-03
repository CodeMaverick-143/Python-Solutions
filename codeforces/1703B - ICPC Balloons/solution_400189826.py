# 1703B - ICPC Balloons
# https://codeforces.com/contest/1703/problem/B
# Submission 400189826 | PyPy 3-64 | 62 ms, 1400 KB

t = int(input())
for _ in range(t):
    n = int(input())
    s = input()


    lst = list(s)
    ans = []
    count = 0

    for i in range(n):
        if lst[i] not in ans:
            count += 2
            ans.append(lst[i])
        else:
            count += 1

    print(count)
