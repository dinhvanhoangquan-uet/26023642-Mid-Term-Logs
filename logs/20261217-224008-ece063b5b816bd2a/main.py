inter = eval(input().strip())
queri = eval(input())
d = []
for i in range(len(queri)):
  for items in inter:
    a, b = items[0], items[1]
    e = []
    if a <= queri[i] <= b:
      c = b - a + 1
    e.append(c)
  print(min(e))
     
    