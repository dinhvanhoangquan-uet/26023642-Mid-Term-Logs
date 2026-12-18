n = list(map(int, input().split()))
X = int(input())
d = []
for i in n:
  for j in n:
    if i+j == X and (j,i) not in d:
      d.append((i,j))
print(len(d))