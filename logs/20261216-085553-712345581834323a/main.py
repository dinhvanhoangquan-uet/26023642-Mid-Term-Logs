n = int(input())
s = list(map(int, input().split()))
d = []
for i in s:
  if i == 7 and s.index(i) not in d:
    d.append(s.index(i))
   
print(d)