#Factorial of a number (parametrized way)

def function(n,i=1,result=1):
    if(n==0 or n==1):
        print("1")
        return
    elif(i>n):
        print(result)
        return
    else:
        function(n,i+1,result*i)

n=int(input("Enter n: "))
function(n)
        

    
    