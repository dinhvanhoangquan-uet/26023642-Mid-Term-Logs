s = input()
a = ""
d = []
for i in range(len(s)):
  if s[i].isdigit():
    a += str(s[i]) 
  else:
    d.append(a)
    a = ""
print(d)
    
    