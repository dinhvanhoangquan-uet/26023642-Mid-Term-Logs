s = list(map(int, input().split()))
len_max = 0
for i in range(len(s)):
  d = [s[i]]
  for j in range(i+1, len(s)):
    if abs(s[j]-s[i]) == 1:
      d.append(s[j])
  if len(set(d)) == 2:
    if len(d) > len_max:
      len_max = len(d)
print(len_max)