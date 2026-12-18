s = input()
a = ""
d = []
for x in s:
  if x.isdigit():
    a += str(x) 
  else:
    d.append(a)
    break
    
    
print(a)
    
    