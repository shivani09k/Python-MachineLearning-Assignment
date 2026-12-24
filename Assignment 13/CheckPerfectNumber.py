# Write a program which accepts one number and checks whether it is perfect number or not

def IsPerfectNumber(No):
    if No <= 1:
        return False
    
    Sum = 0
    for i in range(1, No):
        if(No % i == 0):
            Sum = Sum + i
    return Sum == No

def  main():
    No = int(input("Enter a number : "))
    Result = IsPerfectNumber(No)
    if(Result):
        print(No,"is perfect number")
    else:
        print(No,"is not perfect number")

if __name__ == "__main__":
    main()