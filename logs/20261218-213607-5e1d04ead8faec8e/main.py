s = input()
d = []
a = ""
for i in range(len(s)):
  if s[i].isdigit():
    a += str(s[i]) 
  else:
    a += " "
    break
print(a)
    
    