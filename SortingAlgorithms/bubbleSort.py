def bubbleSort(arr):
    for i in range(len(arr)-1,0,-1):
        for j in range(0,i):
            if(arr[j]>arr[j+1]):
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr

n = int(input("Enter size: "))
arr = []

for i in range(0,n):
    num = int(input("Enter num: "))
    arr.append(num)

print(bubbleSort(arr))


