a, b, c = map(int, input().split())
if a + b < c or a + c < b or b + c < a or a == b == c == 0:
  print("Khong phai tam giac")
elif a == b == c:
  print("Tam giac deu")
elif a == b != c or a == c != b or b == c != a:
  print("Tam giac can")
else:
  print("Tam giac thuong")