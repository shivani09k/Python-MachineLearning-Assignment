# Write a program which accepts one number and prints that many numbers starting from 1
def ManyNumbers(No):
    Data = []
    for i in range (1 ,No+1):
        Data.append(i)
    return Data

def main():
    No = int(input("Enter a number : "))
    Result = ManyNumbers(No)
    print("Many Numbers : ", *Result)

if __name__ == "__main__":
    main()