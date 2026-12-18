def function(arr,i=0,j=None):
    if j is None:
        j=len(arr)-1
    if(i<j):
        arr[i], arr[j] = arr[j], arr[i]
        function(arr,i+1,j-1)
    return arr

arr = [1,2,3,4,2]
print(function(arr))
