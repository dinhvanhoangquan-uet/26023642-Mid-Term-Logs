s = list(input().split())
d = {}
for x in s:
  d[x] = d.get(0, x) + 1
print(d)