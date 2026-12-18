x = eval(input())
y = []
# for i in range(len(x)):
#   y += x[i]
for items in x:
  y.extend(items)
print(y)
