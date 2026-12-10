import math

# gcd=1
# for i in range(min(n1,n2),1,-1):
#     if(n1%i==0 and n2%i==0):
#         gcd=i
#         print(gcd)
#         break

def gcd(n1,n2):
    n1,n2 = abs(n1), abs(n2)
    while(n1>0 and n2>0):
        if(n1>n2):
            n1=n1%n2
        else:
            n2=n2%n1
    if(n1==0):
        return n2
    elif(n2==0):
        return n1

n1 = int(input("Enter n1: "))
n2 = int(input('Enter n2: '))
print(gcd(n1,n2))



