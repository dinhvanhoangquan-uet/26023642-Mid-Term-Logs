s = input()
d = []
a = ""
while True:
  for x in s:
    if x.isdigit():
      a += str(x) 
    else:
      a += " "
      break
print(a)
    
    