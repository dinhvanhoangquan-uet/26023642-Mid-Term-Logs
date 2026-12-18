s = input()
a = ""
for x in s:
  if x.isdigit():
    a += str(x) 
  else:
    a += " "
d = [int(j) for j in a.split()]
print(sum(d), sum(d)/len(d))
    
    