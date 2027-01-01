arr =  [-8,-1,-5]

maximum=float('-inf')
sum=0

for i in range(len(arr)):
    sum+=arr[i]
    if(sum>maximum):
        maximum=sum

    if(sum<0):
        sum=0
    elif(maximum<0):
        maximum=0
print(maximum)
