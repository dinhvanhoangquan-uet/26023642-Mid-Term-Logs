nums = list(map(int, input().strip("[]").strip(",").split()))
m = int(input())
maxx = 0
for i in range(len(nums)):
  for j in range(i+1, len(nums)):
    a = sum(nums[i:j]) % m
    if a > maxx:
      maxx = a
print(maxx)
    