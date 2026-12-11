#Print numbers from n to 1

def function(n,i=1):
    if(n<i):
        return
    print(n)
    function(n-1,i)

n=int(input("Enter n: "))
function(n)
