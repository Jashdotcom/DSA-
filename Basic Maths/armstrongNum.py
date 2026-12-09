n = int(input("Enter n: "))
count=0
while(n>0):
    n=n//10
    count+=1

originalNum=n
sum=0
while(n>0):
    digit=n%10
    n=n//10
    sum=sum+pow(digit,count)
if(sum==originalNum):
    print("True")
else:
    print("False")
