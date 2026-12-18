s = list(map(int, input().split()))
len_max = 0
chuoi_max = []
for i in range(len(s)):
  d = [s[i]]
  for j in range(i+1, len(s)):
    if s[j] >= d[-1]:
      d.append(s[j])
    else:
      break
  if len(d) > len_max:
    len_max = len(d)
    chuoi_max = d
print(*chuoi_max)