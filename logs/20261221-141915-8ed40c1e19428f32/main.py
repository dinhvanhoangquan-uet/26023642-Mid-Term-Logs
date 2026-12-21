s = input().split()
d = {}
for i in s:
  d[i] = d.get(i, 0) + 1  
for m in d:
  for n in d:
    if d[m] > d[n] or ord(m) > ord(n):
      d[m], d[n] = d[n], d[m]
for a, b in d.items():
  print(f"{a}:{b}")
