n = int(input("Enter n: "))

for i in range(0,n):
    ch = chr(ord('A') + i)
    for j in range(0,i+1):
        print(ch,end="")
    print()