n = int(input("Enter n: "))

for i in range(0,n):

    #space
    for j in range(n-i-1):
        print(" ",end="")

    #letter
    ch = ord('A')
    bp = (2*i+1)//2
    for j in range(2*i+1):
        print(chr(ch),end="")
        if(j<bp):
            ch+=1
        else:
            ch-=1

    #space
    for j in range(0,n-i-1):
        print(" ",end="")

    print()