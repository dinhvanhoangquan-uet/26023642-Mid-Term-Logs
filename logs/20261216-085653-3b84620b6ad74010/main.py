n = int(input())
s = list(map(int, input().split()))
d = []
for i in s:
  j = s.pop(i)
  if j == 7:
    d.append(s.index(i))
print(d)