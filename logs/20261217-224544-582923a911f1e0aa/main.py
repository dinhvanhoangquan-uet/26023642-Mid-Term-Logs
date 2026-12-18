inter = eval(input().strip())
queri = eval(input().strip())
d = []
for i in range(len(queri)):
  e = []
  for items in inter:
    a, b = items[0], items[1]
    if a <= queri[i] <= b:
      c = b - a + 1
      e.append(c)
  if not e:
    d.append(-1)
  else:
    d.append(min(e))
print(d)
  
     
    