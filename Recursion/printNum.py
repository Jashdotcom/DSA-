#Print linearly from 1 to N

def function(n,count=1):
    if(count==n+1):
        return
    print(count)
    function(n,count+1)

n=int(input("Enter n: "))
function(n)