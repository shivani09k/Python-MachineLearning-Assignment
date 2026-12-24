# Write a program which accepts one number and prints sum of digits
def SumOfDigits(No):
    No = abs(No)
    if No == 0:
        return False

    Sum = 0
    while No > 0:
        Ans = No % 10
        Sum = Sum + Ans
        No//=10 # for moving to the next digit
    return Sum

def main():
    No = int(input("Enter a number : "))
    Result = SumOfDigits(No)
    print("Addition of digits is : ", Result)

if __name__ == "__main__":
    main()