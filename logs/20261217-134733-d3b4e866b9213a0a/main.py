nums = eval(input())
d = []
for i in range(len(nums)):
  for j in range(i+1, len(nums)):
    dem = 0
    if s[j] < s[i]:
      dem += 1
      d.append(dem)
print(d)      
  