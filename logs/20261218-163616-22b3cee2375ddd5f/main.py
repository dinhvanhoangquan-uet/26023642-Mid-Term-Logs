s = list(map(int, input().split()))
k = int(input())
d = []
for i in range(len(s)):
  if len(str(s[i])) == k:
    d.append(s[i])
  a = sorted(d)
  for j in range(len(a)):
    s[i] = a[j]
print(*s)
    