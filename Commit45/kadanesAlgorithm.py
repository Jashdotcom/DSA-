arr =  [-8,-1,-5]

maximum=float('-inf')
sum=0
for i in range(len(arr)):
    if(sum==0):
        start=i
    sum+=arr[i]

    if(sum>maximum):
        maximum=sum
        ansStart, ansEnd = start, i

    if(sum<0):
        sum=0
    elif(maximum<0):
        maximum=0

subarray = arr[ansStart:ansEnd + 1]
print(subarray)
print(maximum)
