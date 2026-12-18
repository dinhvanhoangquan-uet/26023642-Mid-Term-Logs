s = input().strip("[]").strip(",")
for i in s:
  if s.count(i) > int(len(s)//2):
    print(i)
else:
  print("not found")
  print(s)

