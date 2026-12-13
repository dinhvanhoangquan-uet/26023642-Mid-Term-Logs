n, m = map(int, input().split())
a = list(map(int, input().split()))
for i in range(0, len(a)-m+1):
  print(min(a[i:i+m]))