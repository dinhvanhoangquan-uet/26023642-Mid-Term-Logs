a = list(map(int, input().split()))
b = []
for i in range(len(a)):
  a[i] = a[i] + a[i+1]
  b.append(a[i])
print(b)