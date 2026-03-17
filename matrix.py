a=int(input("enter the na vaule "))
def matrix(a):
    num=1
    for j in  range(a):
        for i in range(j+1):
            print(num, end=" ")
            num=num+1
        print()

matrix(a)

