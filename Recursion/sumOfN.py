#Summation of numbers 1 to n

def function(n,i=1,sum=0):
    if(i>n):
        print(sum)
        return 
    sum=sum+i
    function(n,i+1,sum)

n = int(input("Enter n: "))
function(n)
