#Summation of numbers 1 to n (Functional recursion)

def function(n):
    if(n==0):
        return 0
    return n + function(n-1)

n=int(input("Enter n: "))
print(function(n))