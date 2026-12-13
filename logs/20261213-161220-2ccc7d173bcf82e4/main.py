name = str(input())
sinh_nhat = str(input())
current_year = int(input())
age = current_year - int(sinh_nhat[6:])
if age > 0:
  d={
    "name":name,
    "age":age
  }
  print(d)
else:
  print(f"Calculated age is negative ({age})!")