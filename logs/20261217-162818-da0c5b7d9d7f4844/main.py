n = eval(input())
len_max = 0
for i in range(len(n)):
  d = [n[i]]
  for j in range(i+1, len(n)):
    if n[i] < n[j] and n[j] > n[j-1]:
      d.append(n[j])
    if len(d) > len_max:
      len_max = len(d)
print(len_max)
