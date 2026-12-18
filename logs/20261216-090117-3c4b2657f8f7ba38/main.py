n = int(input())
s = list(map(int, input().split()))
d = []
if 7 in s:
  for i in range(len(s)):
    if s[i] == 7:
      d.append(i)
  print(*d[::-1])
else:
  print("Not found")