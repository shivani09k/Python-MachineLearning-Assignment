# Write a program which accepts one number and prints sum of first N natural numbers
def SumofNumber(No):
    Sum = 0
    for i in range(1, No + 1):
        Sum = Sum + i
    return Sum

def main():
    No = int(input("Enter one number : "))
    Result = SumofNumber(No)
    print("Sum of first N natural number is : ",Result)

if __name__ == "__main__":
    main()