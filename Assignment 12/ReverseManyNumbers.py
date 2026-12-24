# Write a program which accepts one number and prints that many numbers in reverse order

def ReverseManyNumbers(No):
    Data = []
    for i in range (No, 0 , -1):
        Data.append(i)
    return Data

def main():
    No = int(input("Enter a number : "))
    Result = ReverseManyNumbers(No)
    print("Many Numbers : ", *Result)

if __name__ == "__main__":
    main()