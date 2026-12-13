name = str(input())
sinh_nhat = str(input())
current_year = int(input())
age = current_year - int(sinh_nhat[6:])
d={
  "name":name
  "age":age
}
if age > 0:
  print(d)
else: