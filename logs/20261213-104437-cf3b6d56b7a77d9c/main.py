s = input().split()
d = {}
for items in s:
  key, value = items.split(":")
  if key not in d:
    d[key] = [value]
  else:
    d[key].append(value)
  
print(d)