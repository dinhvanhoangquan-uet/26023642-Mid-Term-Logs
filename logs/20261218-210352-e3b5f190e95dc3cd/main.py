s = eval(input().strip())
for i in s:
  if s.count(i) > int(len(s)//2):
    socantim = i
  else:
    print("not found")
print(socantim)

