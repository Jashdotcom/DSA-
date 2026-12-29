def insertionSort(arr):
    for i in range(n):
        j=i
        while(j>0 and arr[j-1]>arr[j]):
            arr[j-1],arr[j] = arr[j],arr[j-1]
            j-=1

    return arr

n = int(input("Enter size: "))
arr = []

for i in range(0,n):
    num = int(input("Enter num: "))
    arr.append(num)

print(insertionSort(arr))