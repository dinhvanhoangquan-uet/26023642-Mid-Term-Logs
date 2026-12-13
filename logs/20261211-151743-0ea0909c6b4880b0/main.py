n = int(input())
a = str(input())
d = []
for i in range(1, n+1):
  if i % 13 == 0:
    d.append(i)
s = n + len(d)
print(len(d))