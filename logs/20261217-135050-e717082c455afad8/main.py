nums = eval(input())
d = []
for i in range(len(nums)):
  for j in range(i+1, len(nums)):
    if nums[j] < nums[i]:
      dem = 0
      dem += 1
    d.append(dem)
      
print(d)      
  