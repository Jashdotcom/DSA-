#Print numbers from 1 to n using backtracking

def function(i,n):
    if(i<1):
        return
    function(i-1,n)
    print(i)

n=int(input("Enter n: "))
function(n,n)