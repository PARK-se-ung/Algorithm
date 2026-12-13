import sys
input = sys.stdin.readline

s = int(input())
switch = list(map(int, input().split()))

for _ in range(int(input())):
    flag, num = map(int, input().split())
    num -= 1
    if flag == 1: 
        for i in range(num, s, num + 1):
            switch[i] = 1 - switch[i]
    else: # flag == 2
        a, b = num, num
        while True:
            if a <= 0 or b >= s - 1 or switch[a - 1] != switch[b + 1] :
                break
            a -= 1
            b += 1
            
        for j in range(a, b + 1):
            switch[j] = 1 - switch[j]

q = s // 20
for i in range(q):
    print(' '.join(map(str, switch[20 * i: 20 * (i + 1)])))
print(' '.join(map(str, switch[20 * q:])))