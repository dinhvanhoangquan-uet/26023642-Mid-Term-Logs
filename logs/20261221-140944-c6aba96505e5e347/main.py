s = input().split().strip()
d = {}
for i in s:
  d[i] = d.get(i, 0) + 1

for a, b in d.items():
  print(f"{a}:{b}")