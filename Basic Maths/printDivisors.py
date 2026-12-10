import math
n = int(input("Enter n: "))

# for i in range(1,n+1):
#     if(n%i==0):
#         print(i,end=" ")
#TC = O(n)

ans=[]
for i in range(1, math.isqrt(n) + 1):
	if n % i == 0:
		ans.append(i)
		ans.sort()
		if i != n // i:
			ans.append(n//i)

print(ans)

#TC = O(sqrt(n)) & Sorting takes O(n log n); n = number of factors
