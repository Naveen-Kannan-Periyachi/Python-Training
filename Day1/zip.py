n=list(map(int,input("enter elements:").split(" ")))

m= list(map(int,input("enter elements:").split(" ")))
x=list(zip(n,m))
for i in x:
    print(i)

n,m=zip(*x)
print(n,m)