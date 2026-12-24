# write a program which accepts one number and checks whether it is divisible by 3 and 5

def CheckDivisible(No):
    return (No % 3 == 0) and (No % 5 == 0)

def main():
    No = int(input("Enter the number : "))
    Result = CheckDivisible(No)
    if(Result):
        print(No,"is divisible by 3 and 5")
    else:
        print(No,"is not divisible by 3 and 5")
        
if __name__ == "__main__":
    main()