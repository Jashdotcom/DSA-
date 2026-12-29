def selectionSort(arr):
    for i in range(len(arr)-1):
        for j in range(i+1,len(arr)):
            if(arr[i]>arr[j]):
                arr[i],arr[j] = arr[j],arr[i]
    return arr

n = int(input("Enter size: "))
arr = []

for i in range(0,n):
    num = int(input("Enter num: "))
    arr.append(num)

print(selectionSort(arr))




