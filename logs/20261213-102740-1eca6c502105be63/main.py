a = list(map(int, input().split()))
b = []
for i in range(len(a)):
  c = a[i] + a[i+1]
  b.append(c)
print(b)