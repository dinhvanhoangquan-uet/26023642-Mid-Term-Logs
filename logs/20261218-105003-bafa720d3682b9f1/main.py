N, T = input().split()
N, T = int(N), int(T)
days = 0
if N > 31 or T > 12:
  print("invalid")
else:
  if T == 1:
    days = N



print(days)
  