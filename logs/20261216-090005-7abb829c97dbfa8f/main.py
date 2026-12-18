n = int(input())
s = list(map(int, input().split()))
d = []
for i in range(len(s)):
  if s[i] == 7:
    d.append(i)
print(sorted(d, reversed))