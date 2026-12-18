s = list(map(int, input().strip().strip("[]").replace(",", " ").split()))
chan = []
le = []
for i in range(len(s)):
  if s[i] % 2 == 0:
    chan.append(s[i])
  else:
    le.append(s[i])
print(sorted(chan) + sorted(le)[::-1])