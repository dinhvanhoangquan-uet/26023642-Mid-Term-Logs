n, k = map(int, input().split())
co_ng = True
while k > n or k < 1:
  n, k = map(int, input().split())
for x in range(n//2):
  y = (n-2*x)/k
  if int(y) == y:
    co_ng = True
    print("YES")
if co_ng = False:
  print("NO")
    
