s = input()
if s.count("[") == s.count("]") and s.count("{") == s.count("}") and s.count("(") == s.count(")") and s.count("<") == s.count(">"):
  print("YES")
else:
  print("NO")