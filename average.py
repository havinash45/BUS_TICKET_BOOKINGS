l1=[12,3,45,67,78]
a=((l1[0]+l1[1]+l1[2]+l1[3]+l1[4])/len(l1))
print(a)
a=0
for i in range(0,len(l1)):
 a=l1[i]+a
a/=len(l1)
print(a)