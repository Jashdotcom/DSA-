import math
n1 = int(input("Enter n1: "))
n2 = int(input('Enter n2: '))

divisors=[]
for i in range(1,min(n1,n2)):
    if(n1%i==0 and n2%i==0):
        divisors.append(i)

gcd=1
for i in range(len(divisors)):
    if(divisors[i]>gcd):
        gcd=divisors[i]

print(gcd)

