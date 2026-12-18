s = list(map(int, input().split()))
d = []
itm = []
for i in range(len(s)):
  if s[i] % 2 == 0 and s[i] > 0:
    d.append(s[i])
    itm.append(i)
for j in range(len(itm)):
  s[itm[j]] = (sorted(d))[j]    
print(s)
    
    