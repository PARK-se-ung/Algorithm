import sys
input = sys.stdin.readline

n, m = map(int, input().split())
rect = [list(input().rstrip())  for _ in range(n)]

def check(s):
	for i in range(n - 1):
		for j in range(m - 1):
			di, dj = i + s, j +s
			if 0< di < n and 0 < dj < m:
				if rect[i][j] == rect[di][j] and rect[i][j] == rect[i][dj] and rect[i][j] == rect[di][dj]:
					return s + 1
	return 1

size = 1
for s in range(1, min(n, m)):
	size = max(size, check(s))

print(size ** 2)
