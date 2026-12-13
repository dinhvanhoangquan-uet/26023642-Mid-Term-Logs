n = int(input())
s = {}
for i in range(n):
  key, value = input().split()
  s[key] = int(value)
k = int(input())
r = {}
for a, b in s.items():
  if b > k:
    r[a] = b
if not r:
  print("EMPTY")
else:
  for key in sorted(r):
    print(key, r[key])