a, b = map(int, input().split())
tong1 = 0
tong2 = 0
for i in range(1, int(a/2)+1):
  if a % i == 0:
    tong1 += i
for j in range(1, int(b/2)+1):
  if b % j == 0:
    tong2 += j
if tong1 == b and tong2 == a:
  print("true")
else:
  print("false")