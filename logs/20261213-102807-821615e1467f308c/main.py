a = list(map(int, input().split()))
b = []
for i in range(0, len(a)+1):
  c = a[i] + a[i+1]
  b.append(c)
print(b)