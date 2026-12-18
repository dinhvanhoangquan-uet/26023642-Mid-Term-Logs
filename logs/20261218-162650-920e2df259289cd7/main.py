s = list(map(int, input().split()))
k = int(input())
d = []
for i in s:
  if len(str(i)) == k:
    s.remove(i)
    d.append(i)
ds = sorted(d) + s
print(ds)
    