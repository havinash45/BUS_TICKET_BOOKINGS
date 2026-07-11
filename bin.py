a=int(input())
b=bin(a)
print(b)
c=len(b)
print (c)
count=0
for i in range(0,c):
  if b[i]=="1":
    count=count+1
print (count)

