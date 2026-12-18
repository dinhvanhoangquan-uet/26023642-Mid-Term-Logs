s = str(input())
find = str(input())
dem = 0
for find in s:
  if find in s:
    dem += 1
    break
print(dem)