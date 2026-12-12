#Factorial of a number (functional recursion)

def function(n):
    if(n==0):
        return 1
    elif(n<0):
        return "Invalid input"
    return n * function(n-1)

n=int(input("Enter n: "))
print(function(n))