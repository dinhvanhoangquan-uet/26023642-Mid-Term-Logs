def count_occurrences(arr: list, x: int) -> int:
  return arr.count(x) for x in arr
  
arr = list(map(int, input().split()))
x = int(input())