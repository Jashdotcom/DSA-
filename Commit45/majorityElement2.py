nums = [-1, -1, -1, 2, 3, 2, 2]

el1, el2 = None, None
count1, count2 = 0, 0

for num in nums:
    if num == el1:
        count1 += 1
    elif num == el2:
        count2 += 1
    elif count1 == 0:
        el1, count1 = num, 1
    elif count2 == 0:
        el2, count2 = num, 1
    else:
        count1 -= 1
        count2 -= 1

n=len(nums)/3
count1,count2=0,0
ans=[]

for num in nums:
    if(num==el1):
        count1+=1
    elif(num==el2):
        count2+=1

if(count1>n):
    ans.append(el1)
if(count2>n):
    ans.append(el2)

print(ans)