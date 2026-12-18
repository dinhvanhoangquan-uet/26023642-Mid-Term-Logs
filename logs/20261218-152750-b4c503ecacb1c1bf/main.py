ds = list(map(int, input().split()))
len_max = 0
for i in range(len(ds)):
  d = [ds[i]]
  for j in range(i+1, len(ds)-1):
    if ds[j] >= ds[i] and ds[j] <= ds[j+1]:
      d.append(ds[j])
  if len(d) > len_max:
    len_max = len(d)
    chuoi_max = d
print(chuoi_max)