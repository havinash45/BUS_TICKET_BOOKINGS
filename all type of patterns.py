a= int(input (" value :"))
for i in range (1,a+1):
  data =i
  for j in  range(a,i-1,-1):
    print(data,end=" ")
    data+=1
  print()
for i in  range (1,a+1):
  print(*range (i,a+1))
for i in range (1,a+1):
  data =1
  for j in  range(a,i-1,-1):
    print(data,end=" ")
    data+=1
  print()
for i in  range (1,a+1):
  print(*range (1,a-i+2))

for i in range (1,a+1):
  data =a-i+1
  for j in  range(a,i-1,-1):
    print(data,end=" ")
    data-=1
  print()
for i in  range (1,a+1):
  print(*range (a-i+1,0,-1))
for i in range (1,a+1):
  data =i
  for j in  range(1,i+1):
    print(data,end=" ")
  print()
for i in  range (1,a+1):
  print((f'{i} ')*i,sep=" ")
for i in range (1,a+1):
  data =a-i+1
  for j in  range(1,i+1):
    print(data,end=" ")
  print()
for i in  range (1,a+1):
  print(f'{a-i+1} '*i,sep=" ")

for i in range (1,a+1):
  data =a
  for j in  range(a,i-1,-1):
    print(data,end=" ")
    data-=1
  print()
for i in  range (a,0,-1):
  print(*range (a,i-1,-1))
for i in range (1,a+1):
  data =1
  print(" "*(a-i),end="")
  for j in  range(1,i+1):
    print(data,end="")
    data+=1
  print(*range(i-1,0,-1),sep="")
  

for i in  range (1,a+1):
  print(" "*(a-i),*range (1,i+1),*range(i-1,0,-1),sep="")