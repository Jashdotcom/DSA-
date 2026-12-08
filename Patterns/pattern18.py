n =  int(input("Enter n: "))

for i in range(n):
    ch = ord('E') - i
    for j in range(ch,ord('E') + 1):
        print(chr(j),end="")
        ch-=1
    print()