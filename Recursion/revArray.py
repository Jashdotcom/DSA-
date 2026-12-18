def function(arr,i=0,j=None):
    if j is None:
        j=len(arr)-1
    for i in range(0,len(arr)//2):
        arr[i], arr[len(arr)-i-1] = arr[len(arr)-i-1], arr[i]
    return arr

arr = [1,2,3,4,2]
print(function(arr))





