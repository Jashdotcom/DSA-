n = int(input("Enter n: "))

for i in range(n):

    #star
    for j in range(n,i,-1):
        print("*",end="")

    #space
    for j in range(0,2*i):
        print(" ",end="")

    #star
    for j in range(n,i,-1):
        print("*",end="")

    print()

initSpace=2*n-2
for k in range(0,n):
    #star
    for l in range(k+1):
        print("*",end="")

    #space
    for l in range(initSpace,0,-1):
        print(" ",end="")

    #star
    for l in range(k+1):
        print("*",end="")

    initSpace-=2
    print()