n = str(input())
for i in range(len(n)):
  so_min = int(n)
  for j in range(i+1, len(n)):
    n[i], n[j] = n[j], n[i]
    if int(n) < so_min:
      so_min = int(n)
print(so_min)
    