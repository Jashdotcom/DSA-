nums=[2,3,-2,4]

maximum=float('-inf')
prefix=1
suffix=1

for i in range(len(nums)):
    if(prefix==0):
        prefix=1
    elif(suffix==0):
        suffix=1
    prefix=prefix*nums[i]
    suffix=suffix*nums[len(nums)-i-1]
    maximum=max(maximum,max(prefix,suffix))

print(maximum)

