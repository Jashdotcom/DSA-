n = int(input("Enter n: "))

largest=0
while(n>0):
    digit=n%10
    n=n//10
    if(digit>largest):
        largest=digit

print(largest)
