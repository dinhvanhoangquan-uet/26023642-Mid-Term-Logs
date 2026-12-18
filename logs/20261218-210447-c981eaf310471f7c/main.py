s = eval(input().strip())
for i in s:
  if s.count(i) > int(len(s)//2):
    print(i)
    break
  else:
    print("not found")
    break