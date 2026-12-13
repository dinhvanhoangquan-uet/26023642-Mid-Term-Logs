a, b = map(int, input().split())
tong = []
for i in range(a, b + 1):
  for j in range(2, int(b**0.5)+1):
    if i % j != 0:
      tong.append(i)
      
print(tong)      