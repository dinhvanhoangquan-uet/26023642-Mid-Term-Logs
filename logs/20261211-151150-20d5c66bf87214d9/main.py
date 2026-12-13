n = int(input())
a = str(input())
d = []
for i in range(1, n+1):
  if i % 13 == 0:
    d.append(i)
s = n + len(d)
if n % 2 == 0:
  if s % 2 == 0:
    if a == "R":
      print(s)
    elif a == "L":
      print(s-1)
  else:
    if a == "R":
      print(s-1)
    elif a == "L":
      print(s)
else:
  if s % 2 == 0:
    if a == "R":
      print(s - len(d) +1)
    elif a == "L":
      print(s+1)
  else:
    if a == "R":
      print(s-1)
    elif a == "L":
      print(s)
  