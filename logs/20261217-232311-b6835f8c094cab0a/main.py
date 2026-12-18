s = list(map(int, input().split()))
len_max = 0
for i in range(len(s)):
  d = [s[i]]
  for j in range(i+1, len(s)):
    if abs(s[j]-s[i]) == 1 or s[i] == s[j]:
      d.append(s[j])
    if len(d) > len_max and max(d) - min(d) == 1:
      len_max = len(d)
print(len_max)