s = input()
a = ""
for x in s:
  if x.isdigit():
    a += str(x) 
  else:
    a += " "
d = [int(j) for j in a.split()]
if not d:
  print(0, 0)
else:
  if sum(d) % len(d) == 0:
    tb = sum(d)//len(d)
  else:
    tb = sum(d)/ len(d)
  print(sum(d), tb)
    