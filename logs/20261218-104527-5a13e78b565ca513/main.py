n = list(map(int, input().split()))
k = int(input())
tong = 0
for i in n:
  if len(str(i)) == k:
    tong += i
print(tong)
  