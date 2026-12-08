n = int(input("Enter n: "))
count=1

for i in range(1,n+1):
    end=count+i
    for j in range(count,end):
        print(j,end=" ")
        count=end
    print()
