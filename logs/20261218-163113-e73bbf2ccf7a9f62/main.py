s = list(map(int, input().split()))
k = int(input())
d = []
for i in s:
  if len(str(i)) == k:
    d.append(i)
  s[s.index(i)] = d[d.index(i)]
print(*s)
    