s = input().split()
d = {}
for i in s:
  d[i] = d.get(i, 0) + 1
# for j in range(len(d)-1):
#   for k in range(len(d)-1-i):
#     if d[i][1] < d[j][1] and d[j][1] > d[j-1][1]:
#       d[j], d[]
for a, b in d.items():
  print(f"{a}:{b}")
  print(d[1])