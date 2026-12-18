s = input().strip()
while "()" in s or "[]" in s or "{}" in s or "<>" in s:
  s = s.replace("()","").replace("[]","").replace("{}","").replace("<>","")
if s == "":
  print("YES")
else:
  print("NO")