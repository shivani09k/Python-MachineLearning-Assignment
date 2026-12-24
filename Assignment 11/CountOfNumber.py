# Write a program which accepts one number and prints count of digits in that number
def CountOfNumber(No):
    No = abs(No) # abs converts to positive number
    if No == 0:
        return True
    
    Count = 0
    while No > 0 :
        No //= 10   # similar to the len(str(num))
        Count = Count + 1
    return Count

def main():
    No = int(input("Enter one number : "))
    Result = CountOfNumber(No)
    print("Count of number is : ",Result)


if __name__ == "__main__":
    main()