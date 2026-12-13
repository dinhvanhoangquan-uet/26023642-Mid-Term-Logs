a = list(map(int, input().split()))
b = []
tong = 0
for x in a:
  tong += x
  b.append(tong)
print(tong)