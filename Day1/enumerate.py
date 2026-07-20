n=list(map(int,input("enter elements:").split(" ")))

for i,ele in enumerate(n):
    print(i,ele)

m= list(map(int,input("enter elements:").split(" ")))

for i,ele in zip(n,m):
    print("Zipped :",i,ele)
