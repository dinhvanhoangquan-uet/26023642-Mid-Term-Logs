n = int(input())
d = []
for i in range(1, int(n/2)+1):
  if n % i == 0:
    for j in range(2, int(i**0.5)+1):
      if i % j == 0 and i not in d:
        d.append(i)
print(len(d))
        
    