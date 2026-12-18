def count_occurrences(arr: list, x: int) -> int:
  return arr.count(x)
  
arr = list(map(int, input().split()))
x = int(input())
print(count_occurrences(arr, x))