def process_scores(data): 
  if not data:
    return 0.0, []
  tong = 0
  for i in range(len(data)):
    tong += data[i][1]
  tb = tong/len(data)
  ds = []
  for j in range(len(data)):
    if data[j][1] >= tb:
      ds.append(data[j][0])
  ds.sort()
  return str((tb, ds)).replace("'", '"')
    
     
  
data = eval(input())
print(process_scores(data))