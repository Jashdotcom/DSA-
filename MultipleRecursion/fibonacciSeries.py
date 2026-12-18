def function(n):
    if(n<=1):
        return n
    return function(n-1) + function(n-2)

n = int(input("Enter n: "))
print(function(n))
