x0, y0 = map(float, input().split())
k = float(input())
x1, y1 = map(float, input().split())
s = ((x1-x0)**2 + (y1-y0)**2)**0.5
if s > k:
  print(f"A({x1:.2f}, {y1:.2f}) nam ngoai duong tron")
elif s == k:
  print(f"A({x1:.2f}, {y1:.2f}) nam tren duong tron")
else:
  print(f"A({x1:.2f}, {y1:.2f}) nam trong duong tron")