# Write a program which accepts one number and print all even numbers till that number
def CheckEvenNumber(No):
    Data = []
    for i in range (1 , No + 1):
        if (i % 2 == 0):
            Data.append(i)
    return Data

def main():
    No = int(input("Enter one number : "))
    Result = CheckEvenNumber(No)
    print("Even numbers are : ",*Result)

if __name__ == "__main__":
    main()