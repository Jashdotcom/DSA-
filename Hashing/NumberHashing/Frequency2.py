#Print frequency of number using map()

n = int(input("Enter number of elements: "))
arr = list(map(int,input("Enter elements: ").split()))

freq={}

for num in arr:
    freq[num] = freq.get(num,0) + 1

q = int(input("Enter number of queries: "))

for _ in range(q):
    x = int(input("Enter number to search: "))
    print(freq.get(x,0))
