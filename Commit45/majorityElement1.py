def majorityElement(nums):
    el=None
    count=0

    for i in range(len(nums)):
        if(count==0):
            el=nums[i]
            count=1
        elif(nums[i]==el):
            count+=1
        elif(nums[i]!=el):
            count-=1
    act_count=0
    for num in nums:
        if(num==el):
            act_count+=1

    if act_count>len(nums)/2:
        return el

nums=[7, 0, 0, 1, 7, 7, 2, 7, 7]
print(majorityElement(nums))

        