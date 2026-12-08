n = int(input("Enter n: "))
for i in range(n):
    start = ord('C')
    end = ord('C') - i
    for j in range(start,end+i+1):
        print(chr(j), end=" ")
    print()