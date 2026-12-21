s = input().split()
d = {}
for i in s:
  d[i] = d.get(i, 0) + 1

for a, b in sorted(d).items():
  print(f"{a}:{b}")