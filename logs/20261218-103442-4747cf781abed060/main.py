arr = list(map(int, input().split()))
dem = 0
for i in set(arr):
  if i == 0:
    dem += arr.count(0)
  else:
    if arr.count(i) > i:
      dem += (arr.count(i) - i)
    elif arr.count(i) < i:
      dem += (arr.count(i))
print(dem)
