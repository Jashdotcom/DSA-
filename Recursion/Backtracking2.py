#Print number n to 1 using backtracking

def function(n,i=1):
    if(i>n):
        return
    function(n,i+1)
    print(i)

n = int(input("Enter n: "))
function(n)