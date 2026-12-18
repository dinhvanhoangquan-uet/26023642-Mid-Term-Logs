s = input().strip("[]").strip(",")
for i in s:
  if s.count(i) > (len(s)//2):
    print(i)
  else:
    print("not found")

