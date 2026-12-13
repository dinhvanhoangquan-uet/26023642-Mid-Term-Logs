s = input().split()
d = {}
for items in s:
  key, value = items.split(".")
  for key in items:
    d[key] = value
print(d)