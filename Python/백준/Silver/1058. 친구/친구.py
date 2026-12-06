import sys
input = sys.stdin.readline

n = int(input())
temp = [list(input().rstrip()) for _ in range(n)]

adj = [[0] * n for _ in range(n)]

for i in range(n):
    for j in range(n):
        if temp[i][j] == 'Y':
            adj[i][j] = 1
            for k in range(n):
                if k != i and temp[j][k] == 'Y':
                    adj[i][k] = 1

print(max(sum(adj[i]) for i in range(n)))