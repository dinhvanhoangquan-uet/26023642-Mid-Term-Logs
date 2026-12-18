s = str(input())
find = str(input())
dem = 0
for i in range(len(s) - len(find) + 1):
  if s[i:i+len(find)] == find:
    dem += 1
print(dem)
# print(s.count(find))