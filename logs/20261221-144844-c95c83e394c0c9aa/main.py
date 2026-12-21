n, k = map(int, input().split())
dem = 0
while k > n or k < 1:
  n, k = map(int, input().split())
for x in range(n//2):
  y = (n-2*x)/k
  if int(y) == y and y > 0 or (x > 0 and y == 0):
    dem += 1
if dem == 1:
  print("YES")
elif dem == 0:
  print("NO")


    
