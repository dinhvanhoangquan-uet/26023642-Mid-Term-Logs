n = list(map(int, input().split()))
k = int(input())
tong = 0
for i in n:
  dem = 0
  while i > 0:
    i //= 10
    dem += 1
    if dem == k:
      tong += i
print(tong)
  