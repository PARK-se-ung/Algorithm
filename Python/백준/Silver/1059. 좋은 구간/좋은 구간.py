import sys
input = sys.stdin.readline

l = int(input())
S = list(map(int, input().split()))
n = int(input())

lower, upper = 0, float('inf')

for s in S:
    if s <= n: lower = max(lower, s)
    else: upper = min(upper, s)

if lower == n: print(0)
else:
    print(upper - lower - 2 + (n - lower - 1) * (upper - n - 1))