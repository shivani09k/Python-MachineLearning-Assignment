# Write a program which accepts one number and check whether it is palindrome or not

def CheckPalindromeNo(No):
    No = abs(No)
    if No == 0:
        return False

    reversedNo = 0
    originalNo = No
    while No > 0:
        Ans = No % 10
        reversedNo = reversedNo * 10 + Ans
        No//=10 # for moving to the next digit

    if (reversedNo == originalNo):
        return True
    else:
        return False

def main():
    No = int(input("Enter a number : "))
    Result = CheckPalindromeNo(No)
    if(Result):
        print(No, "is a palindrome number")
    else:
        print(No, "is not a palindrome number")

if __name__ == "__main__":
    main()
