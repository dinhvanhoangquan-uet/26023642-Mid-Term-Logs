def binary_search(arr, target):
  for x in arr:
    if x == target:
      return arr.index(x) + 1
    return -1

arr = list(map(int, input().split()))
target = int(input())
print(binary_search(arr, target))
