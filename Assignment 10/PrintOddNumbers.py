# Write a program which accepts one number and print all Odd numbers till that number
def CheckOddNumber(No):
    Data = []
    for i in range (1 , No + 1):
        if (i % 2 != 0):
            Data.append(i)
    return Data

def main():
    No = int(input("Enter one number : "))
    Result = CheckOddNumber(No)
    print("Odd numbers are : ",*Result)

if __name__ == "__main__":
    main()