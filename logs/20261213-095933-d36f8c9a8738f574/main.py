a, b = map(int, input().split())
la_snt = True
for i in range(a, b+1):
  d = []
  for j in range(2,int(i**0.5)+1):
    if i % j == 0:
      la_snt = False
  if la_snt:
    d.append(i)
print(sum(d))
      