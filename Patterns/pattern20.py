n = int(input("Enter n: "))

initSpace=2*n-2
for i in range(0,n):
    #star
    for j in range(i+1):
        print("*",end="")

    #space
    for j in range(initSpace,0,-1):
        print(" ",end="")

    #star
    for j in range(i+1):
        print("*",end="")

    initSpace-=2
    print()

for k in range(n):

    #star
    for l in range(n-1,k,-1):
        print("*",end="")

    #space
    for l in range(0,2*k+2):
        print(" ",end="")

    #star
    for l in range(n-1,k,-1):
        print("*",end="")

    print()