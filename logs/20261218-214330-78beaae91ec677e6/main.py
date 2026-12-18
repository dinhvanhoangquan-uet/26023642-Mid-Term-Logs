s = input()
a = ""
for x in s:
  if x.isdigit():
    a += str(x) 
  else:
    a += " "
d = [int(j) for j in a.split()]
tb = sum(d)/len(d)
if sum(d) % len(d) == 0:
  print(sum(d), int(tb))
else:
  print(sum(d), tb)
    
    