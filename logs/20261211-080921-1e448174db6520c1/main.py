a, b = map(int, input().split())
tong = 0
for i in range(a, b + 1):
  for j in range(2, int(i**0.5)+1):
    if i % j == 0:
      break
  tong += 1
print(tong)      