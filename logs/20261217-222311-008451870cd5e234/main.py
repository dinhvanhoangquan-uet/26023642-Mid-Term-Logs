inter = eval(input())
queri = eval(input())
d = []
for i in range(len(queri)):
  len_min = 0
  for items in inter:
    a, b = items[0], items[1]
    if a <= queri[i] <= b:
      c = b - a + 1
      if c > len_min:
        len_min = c
        d.append(len_min)
      else:
        d.append(-1)
print(d)      
    