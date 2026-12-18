def binary_search(arr, left, right, target):
  mid = (left + right)//2
  if arr[mid] == target:
    return mid
  elif arr[mid] < target:
    right -= 1
  else:
    left += 1
arr = list(map(int, input().split()))
target = int(input())
print(binary_search(arr, 0, len(arr)-1, target))
