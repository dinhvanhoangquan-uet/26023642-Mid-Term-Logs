def count_max(arr):
  dem_max = 0
  sln = 0
  for i in arr:
    x = arr.count(i)
    if x > dem_max:
      dem_max = x
      sln = i
  print(f"{sln} xuat hien nhieu nhat, som nhat, {dem_max} lan") 
arr = list(map(int, input().split()))
count_max(arr)