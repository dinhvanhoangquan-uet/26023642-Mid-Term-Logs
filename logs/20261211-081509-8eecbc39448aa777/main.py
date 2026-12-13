a, b = map(int, input().split())
tong = []
for i in range(a, b + 1):
  la_snt = True
  for j in range(2, int(i**0.5)+1):
    if i % j != 0:
      la_snt = False
      break
  if la_snt:
    tong += i
      
print(tong)      