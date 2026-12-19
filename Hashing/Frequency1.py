#Print frequencies of numbers in an array without using map()
n = int(input("Enter number of elements: "))

arr = [0] * n
for i in range(n):
    arr[i] = int(input("Enter element: "))

freq = {}

for num in arr:
    freq[num] = freq.get(num, 0) + 1

q = int(input("Enter number of queries: "))

for _ in range(q):
    x = int(input("Enter number to search: "))
    print(freq.get(x, 0))