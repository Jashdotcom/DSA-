#Summation of numbers 1 to n (Parametrized Way)

def function(n,i=1,sum=0):
    if(i>n):
        print(sum)
        return 
    function(n,i+1,sum+i)

n = int(input("Enter n: "))
function(n)
