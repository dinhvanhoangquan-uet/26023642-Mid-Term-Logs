n = int(input())
for i in range(n):
  a = input().split()
nemo = a.index("Nemo")
name1 = a[nemo-1]
name2 = a[nemo+1]
print(f"{name1} and {name2}")