n = int(input())
s = list(map(int, input().split()))
if 7 in s:
  print(s.count(7))
else:
  print("Not found")