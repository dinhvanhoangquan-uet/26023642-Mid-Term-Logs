# def bubble_sort(arr):
#   for i in range(len(arr)-1):
#     for j in range(len(arr)-1-i):
#       if arr[j] > arr[j+1]:
#         arr[j], arr[j+1] = arr[j+1],arr[j]
#   return arr      
# arr = list(map(int, input().split()))
# print(*bubble_sort(arr))
def selection_sort(arr):
  for i in range(len(arr)):
    min_i = i
    for j in range(i+1, len(arr)):
      if arr[j] < arr[min_i]:
        min_i = j
    arr[i], arr[min_i] = arr[min_i], arr[i]
  rerturn arr
arr = list(map(int, input().split()))
print(selection_sort(arr))
