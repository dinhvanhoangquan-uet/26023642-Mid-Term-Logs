arr = list(map(int, input().split()))
dem = 0
for i in range(len(arr)):
  if arr.count(arr[i]) > arr[i]:
    dem += (arr.count(arr[i]) - arr[i])
  elif arr.count(arr[i]) < arr[i]:
    dem += (arr.count(arr[i]))
print(dem)
