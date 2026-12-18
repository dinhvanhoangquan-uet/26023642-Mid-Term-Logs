s = input().strip()
if s.count("{") == s.count("}") and s.count("[") == s.count("]") and s.count("(") == s.count(")") and s.count("<") == s.count(">") and not "{)}":
  print("YES")
else:
  print("NO")