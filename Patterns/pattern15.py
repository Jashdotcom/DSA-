n = int(input("Enter n: "))

for i in range(0,n):
    ch = ord('A')

    for j in range(ch,ch+(n-i)):
        print(chr(j), end=" ")
    print()