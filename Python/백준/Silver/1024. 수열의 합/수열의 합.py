import sys
input = sys.stdin.readline

def in_boundary(n):
    M = 1
    while n >= (M * (M - 1)) // 2: 
        M += 1
    return M - 1

def acronym(n, l, b):
    if l <= min(100, b): 
        upper, lower = 2 * n + l * (1 - l), 2 * l
        if upper % lower == 0: return [upper // lower + i for i in range(l)]
        return acronym(n, l + 1, b)
    return -1

n, l = map(int, input().split())
result = acronym(n, l, in_boundary(n))
if result == -1: print(-1)
else: print(' '.join(map(str, result)))