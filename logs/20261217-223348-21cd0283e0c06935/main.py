inter = eval(input())
queri = eval(input())
d = []
for i in range(len(queri)):
  for items in inter:
    a, b = items[0], items[1]
    if a <= queri[i] <= b:
      c = b - a + 1
      len_min = c
      if c < len_min:
        len_min = c
    d.append(c)
print(d)
     
    