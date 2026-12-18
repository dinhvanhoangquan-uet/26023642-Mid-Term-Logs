ds = list(map(int, input().split()))
len_max = 0
ans = None
chuoi_max = []
for i in range(len(ds)):
  d = [ds[i]]
  for j in range(i+1, len(ds)):
    if ds[j] >= d[-1]:
      d.append(ds[j])
  if len(d) > len_max or (len(d) == len(max) and d[0] < ans):
    len_max = len(d)
    d[0] = ans
    chuoi_max = d
print(*chuoi_max)