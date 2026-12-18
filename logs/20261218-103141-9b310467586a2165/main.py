arr = list(map(int, input().split().strip()))
dem = 0
for i in range(len(set(arr))):
  if arr[i] == 0:
    dem += arr.count(0)
  else:
    if arr.count(arr[i]) > arr[i]:
      dem += (arr.count(arr[i]) - arr[i])
    elif arr.count(arr[i]) < arr[i]:
      dem += (arr.count(arr[i]))
print(dem)
