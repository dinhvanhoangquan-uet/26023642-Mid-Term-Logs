ds = list(map(int, input().split()))
len_max = 0
chuoi_max = []
for i in range(len(ds)):
  d = [ds[i]]
  for j in range(i+1, len(ds)):
    if ds[j] >= d[-1]:
      d.append(ds[j])
    elif len(d) > = 2 and ds[j] >= d[-2]:
      d[-1] = d[j]
  if len(d) > len_max or (len(d) == len_max and d[0] < ans):
    len_max = len(d)
    ans = d[0]
    chuoi_max = d
print(*chuoi_max)