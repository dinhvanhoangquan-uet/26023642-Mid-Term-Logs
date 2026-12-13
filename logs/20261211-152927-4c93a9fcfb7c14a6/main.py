n = int(input())
a = str(input())
d = []
for i in range(1, n+1):
  if i % 13 == 0:
    d.append(i)
s = n + len(d)
if len(d) % 2 == 0:
  if n % 2 == 0:
    if a == "R":
      print(s)
    else:
      print(s+1)
  else:
    if a == "R":
      print(s+2)
    else:
      print(s-1)
else:
  if n % 2 == 0:
    if a == "L":
      print(s)
    else:
      print(s-1)
  else:
    if a == "L":
      print(s+1)
    else:
      print(s-2)