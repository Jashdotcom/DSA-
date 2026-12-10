import math
n = int(input("Enter n: "))

# originalNum=n
# divisors=[]
# for i in range(1,n):
#     if(n%i==0):
#         divisors.append(i)

# n=originalNum
# sum=0
# for i in range(len(divisors)):
#     sum+=divisors[i]

# if(sum==n):
#     print("Perfect")
# else:
#     print("Not")

#This takes a very large time complexity

if(n<=1):
	print("False")
	
else:
    sum=1
    for i in range(2,math.isqrt(n)+1):
        if(n%i==0):
            sum+=i
            if(i!=n//i):
                sum+=n//i

if(sum==n):
    print("True")
else:
    print("False")

