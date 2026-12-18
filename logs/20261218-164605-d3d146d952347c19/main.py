s = list(map(int, input().split()))
k = int(input())
d = []
itm = []
for i in range(len(s)):
  if len(str(s[i])) == k:
    d.append(s[i])
    itm.append(i)
a = sorted(d)[::-1]
for j in range(len(a)):
  s[itm[j]] = a[j]
print(*s)
    