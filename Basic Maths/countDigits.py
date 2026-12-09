n = int(input("Enter n: "))

count=0
while(n>0):
    digit=n%10
    n=int(n/10)
    count+=1

print("Number of digits:",count)