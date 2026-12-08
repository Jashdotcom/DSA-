n = int(input("Enter n: "))

for i in range(0,n):
    #space
    for j in range(0,i):
        print(" ", end="")    
    
    #star
    for j in range(2*n-(2*i+1)):
        print("*", end="")

    #space
    for j in range(0,i):
        print(" ", end="")
    
    print()