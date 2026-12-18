inter = eval(input())
queri = eval(input())
d = []
for i in range(len(queri)):
  e = []
  for items in inter:
    a, b = items[0], items[1]
    if a <= queri[i] <= b:
      c = b - a + 1
      e.append(c)
    d.append(min(e))
print(d)
     
    