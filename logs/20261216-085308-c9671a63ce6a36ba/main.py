n = int(input())
s = list(map(int, input().split()))
d = []
for i in s:
  if i == 7:
    d.append(s.index(i))
    continue
print(d)