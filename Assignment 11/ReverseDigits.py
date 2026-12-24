# Write a program which accepts one number and print reverse of that number

def ReverseDigits(No):
    No = abs(No)
    if No == 0:
        return False

    reversedNo = 0
    while No > 0:
        Ans = No % 10
        reversedNo = reversedNo * 10 + Ans
        No//=10 # for moving to the next digit
    return reversedNo

def main():
    No = int(input("Enter a number : "))
    Result = ReverseDigits(No)
    print("Reversed Number is : ", Result)

if __name__ == "__main__":
    main()