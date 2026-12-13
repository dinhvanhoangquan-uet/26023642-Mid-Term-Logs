n = int(input())
a = str(input())
if n % 2 == 0:
  if a == "L":
    s = n - 1
    if s % 13 != 0:
      print(s)
    else:
      print(s-2)
  if a == "R":
    s = n
    if s % 13 != 0:
      print(s)
    else:
      print(s-1)
      
  