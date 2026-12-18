n = input()
k = int(input())
kq = ""
start = 0
for i in range(k):
  end = len(n) - (k - i) + 1
  doan = n[start:end]
  sln = max(doan)
  kq += sln
  start += doan.index(sln) + 1
print(kq)