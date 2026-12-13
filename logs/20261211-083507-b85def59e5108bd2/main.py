n, m = map(int, input().split())
s = list(map(int, input().split()))
for i in range(n-m +1):
  print(min(s[i:i+3]), end = " ")