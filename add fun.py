a= int (input())
b=int(input())
c=input()
def sum(x,y,z):
  if z=="+":
    f=x+y
    return f
  else:
    g=y*x
    return g
z=sum(a,b,c)
print(z)