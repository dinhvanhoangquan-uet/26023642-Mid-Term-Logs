a = tuple(map(int, input().split()))
k = int(input())
k = k % len(a)
print(a[k:]+a[:k])