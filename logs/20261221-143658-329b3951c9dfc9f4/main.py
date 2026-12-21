n, k = map(int, input().split())
while k > n or k < 1:
  n, k = map(int, input().split())
for x in range(n//2):
  y = (n-2*x)/k
  if int(y) == y:
    print("YES")
else:
  print("NO")