n = int(input("Enter n: "))

for i in range(0,n):
    #space
    for j in range(0,n-i-1):
        print(" ", end="")    
    
    #star
    for j in range(2*i+1):
        print("*", end="")

    #space
    for j in range(0,n-i-1):
        print(" ", end="")

    print()

for k in range(0,n):
    #space
    for l in range(0,k):
        print(" ", end="")    
        
    #star
    for l in range(2*n-(2*k+1)):
        print("*", end="")
    
    #space
    for l in range(0,k):
        print(" ", end="")
    
    print()