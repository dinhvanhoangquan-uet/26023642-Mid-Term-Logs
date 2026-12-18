s = input()
a = ""
for x in s:
  if x.isdigit():
    a += str(x)
  else:
    continue
print(a)
    
    