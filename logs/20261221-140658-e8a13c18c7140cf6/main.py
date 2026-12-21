s = input().split()
d = {}
for i in s:
  d[i] = d.get(i, 0) + 1
d.sort()
for a, b in d.items():
  print(f"{a}:{b}")