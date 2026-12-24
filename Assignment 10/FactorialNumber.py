# Write a program which accepts one number and print factorial of that number 

def Factorial(No):
    Ans = 1
    for i in range (1,No + 1):
        Ans = Ans * i
    return Ans

def main():
    No = int(input("Enter the number : "))
    Result = Factorial(No)
    print("Factorial of",No, "is : ",Result)

if __name__ == "__main__":
    main()