n = int(input())
d = []
for i in range(n):
  a = input().strip()
  d.append(a)
nemo = d.index("Nemo")
name1 = d[(nemo-1)%n]
name2 = d[(nemo+1)%n]
print(f"{name1} and {name2}")