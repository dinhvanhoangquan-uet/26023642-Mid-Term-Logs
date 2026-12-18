s = input()
a = ""
for x in s:
  if x.isdigit():
    a += str(x)
    continue
  else:
    break
print(a)
    
    