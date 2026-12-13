def sum_scores_by_course(records):
  result = {}
  for a, b in records:
    result[a] = result.get(a, 0) + b
  return result
n = int(input())
records = []
for i in range(n):
  key, value = tuple(input().split())
  value = int(value)
  records.append((key, value))
s = sum_scores_by_course(records)
for k, v in s.items():
  print(k, v)