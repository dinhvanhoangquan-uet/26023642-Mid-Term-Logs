a = tuple(map(int, input().split()))
k = int(input())
k = len(a)%k
print(a[k:]+a[:k])