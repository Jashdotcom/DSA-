n = int(input("Enter n: "))

for i in range(1,n+1):
    ch = ord('A')
    for j in range(ch,ch+i):
        print(chr(j),end=" ")
    print()