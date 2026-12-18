N, T = input().split()
N, T = int(N), int(T)
days = 0
if N > 31 or T > 12 or (T == 2 and N > 29):
  print("invalid")
else:
  if T == 1:
    days = N
  elif T == 2:
    days = 31 + N
  elif T == 3:
    days = 31 + 29 + N
  elif T == 4:
    days = 31 + 29 + 30 + N

  print(days)
  